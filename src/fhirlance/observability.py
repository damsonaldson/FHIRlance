"""PHI-free observability, structured JSON audit logging, Prometheus metrics, and OTel tracing."""

from __future__ import annotations

import contextlib
import hashlib
import json
import os
import re
import secrets
import sys
import threading
import uuid
from collections.abc import Collection, Iterator, Mapping, Sequence
from contextvars import ContextVar, Token
from dataclasses import dataclass, field, fields, is_dataclass
from datetime import datetime, timezone
from typing import Any, TextIO

LOG_FORMATS: frozenset[str] = frozenset({"json", "text"})
LOG_FORMAT_ENV = "FHIRLANCE_LOG_FORMAT"
OTEL_ENDPOINT_ENV = "OTEL_EXPORTER_OTLP_ENDPOINT"
OTEL_SERVICE_NAME_ENV = "OTEL_SERVICE_NAME"
DEFAULT_OTEL_SERVICE_NAME = "fhirlance"
PROVENANCE_EXTENSION_URL = "https://fhirlance.dev/fhir/StructureDefinition/validation-provenance"
PROMETHEUS_CONTENT_TYPE = b"text/plain; version=0.0.4; charset=utf-8"

_VALIDATION_DURATION_BUCKETS: tuple[float, ...] = (
    0.0001,
    0.00025,
    0.0005,
    0.001,
    0.0025,
    0.005,
    0.01,
    0.025,
    0.05,
    0.1,
    0.25,
    0.5,
    1.0,
    2.5,
    5.0,
)
_TX_REMOTE_DURATION_BUCKETS: tuple[float, ...] = (
    0.005,
    0.01,
    0.025,
    0.05,
    0.1,
    0.25,
    0.5,
    1.0,
    2.5,
    5.0,
    10.0,
)

_TRACEPARENT_RE = re.compile(r"^([0-9a-f]{2})-([0-9a-f]{32})-([0-9a-f]{16})-([0-9a-f]{2})\Z")
_REQUEST_ID_SAFE_RE = re.compile(r"^[A-Za-z0-9._:/-]{1,128}\Z")
_FHIRPATH_LOC_RE = re.compile(
    r"^[A-Za-z][A-Za-z0-9_]*(?:\[\d+\])?(?:\.[A-Za-z][A-Za-z0-9_]*(?:\[\d+\])?)*\Z"
)
_RULE_ID_RE = re.compile(r"^[A-Za-z][A-Za-z0-9_-]{0,31}\Z")
_NESTED_PREFIX_STRIP_RE = re.compile(r"^(?:(?:entry\[\d+\]\.resource|contained\[\d+\]):\s*)+")
_INVARIANT_KEY_RE = re.compile(r"^Invariant\[([A-Za-z][A-Za-z0-9_-]{0,31})\]")
_EXT1_RE = re.compile(r"\bext-1\b")
_PROFILE_URL_SAFE_RE = re.compile(
    r"^(?:https?://|urn:)[A-Za-z0-9._~:/#\[\]@!$&'()*+,;=%|-]{1,256}\Z"
)
_ZERO_TRACE_ID = "0" * 32
_ZERO_SPAN_ID = "0" * 16
_UNKNOWN_PROFILE_SENTINEL = "<unknown>"


# ---------------------------------------------------------------------------
# 1. Correlation & W3C TraceContext
# ---------------------------------------------------------------------------


@dataclass(frozen=True, slots=True)
class TraceContext:
    """Request correlation identifiers (W3C traceparent + X-Request-Id)."""

    trace_id: str
    span_id: str
    parent_span_id: str | None
    trace_flags: str
    request_id: str

    @property
    def traceparent(self) -> str:
        """Render W3C ``traceparent`` header value."""
        return f"00-{self.trace_id}-{self.span_id}-{self.trace_flags}"


def parse_traceparent(raw: str | None) -> tuple[str, str, str] | None:
    """Parse a W3C ``traceparent`` header into ``(trace_id, parent_span_id, flags)``."""
    if not raw:
        return None
    match = _TRACEPARENT_RE.match(raw.strip().lower())
    if not match:
        return None
    version, trace_id, parent_span_id, flags = match.groups()
    if version == "ff" or trace_id == _ZERO_TRACE_ID or parent_span_id == _ZERO_SPAN_ID:
        return None
    return trace_id, parent_span_id, flags


def sanitize_request_id(raw: str | None) -> str:
    """Return a safe ``X-Request-Id`` or generate a fresh UUIDv4."""
    if raw:
        cleaned = raw.strip()
        if _REQUEST_ID_SAFE_RE.match(cleaned):
            return cleaned
    return str(uuid.uuid4())


def extract_trace_context(
    request_id_header: str | None,
    traceparent_header: str | None,
) -> TraceContext:
    """Build a :class:`TraceContext` from incoming HTTP headers."""
    parsed = parse_traceparent(traceparent_header)
    span_id = secrets.token_hex(8)
    if parsed is not None:
        trace_id, parent_span_id, flags = parsed
    else:
        trace_id = secrets.token_hex(16)
        parent_span_id = None
        flags = "01"
    return TraceContext(
        trace_id=trace_id,
        span_id=span_id,
        parent_span_id=parent_span_id,
        trace_flags=flags,
        request_id=sanitize_request_id(request_id_header),
    )


# ---------------------------------------------------------------------------
# 2. Strict PHI-Free Sanitization & Issue Metadata Extraction
# ---------------------------------------------------------------------------


def _get_formatter_helpers() -> tuple[frozenset[str], Any, Any]:
    from fhirlance.formatters import (  # noqa: PLC0415
        FHIR_RESOURCE_TYPES,
        _classify_issue_code,
        _extract_expression,
    )

    return FHIR_RESOURCE_TYPES, _classify_issue_code, _extract_expression


def sanitize_resource_type(resource_type: str | None) -> str:
    """Allowlist ``resource_type`` against known FHIR resource types."""
    fhir_types, _, _ = _get_formatter_helpers()
    if resource_type and resource_type in fhir_types:
        return resource_type
    return "unknown"


def sanitize_profile_urls(
    urls: Sequence[str],
    allowed_profiles: Collection[str] | None = None,
) -> tuple[str, ...]:
    """Filter profile URLs against known loaded profiles (never logging untrusted client URLs)."""
    result: list[str] = []
    seen: set[str] = set()
    for raw in urls:
        cleaned = raw.strip()
        if not cleaned:
            continue
        if allowed_profiles is not None:
            base_url = cleaned.split("|", maxsplit=1)[0]
            if cleaned in allowed_profiles or base_url in allowed_profiles:
                candidate = cleaned if _PROFILE_URL_SAFE_RE.match(cleaned) else base_url
            else:
                candidate = _UNKNOWN_PROFILE_SENTINEL
        elif _PROFILE_URL_SAFE_RE.match(cleaned):
            candidate = cleaned
        else:
            continue
        if candidate not in seen:
            seen.add(candidate)
            result.append(candidate)
    return tuple(result)


_TERM_MARKERS: tuple[str, ...] = (
    "not in required ValueSet",
    "ValueSet",
    "CodeSystem",
    "grammar system",
)


def _extract_rule_id(issue_str: str) -> str:
    stripped = _NESTED_PREFIX_STRIP_RE.sub("", issue_str.strip())
    if stripped.startswith("Structural["):
        return "structural"
    if stripped.startswith("Terminology["):
        return "terminology"
    if stripped.startswith("Profile["):
        return (
            "must-support"
            if ("MustSupport" in stripped or "mustSupport" in stripped)
            else "profile"
        )
    inv_match = _INVARIANT_KEY_RE.match(stripped)
    if inv_match:
        return inv_match.group(1)
    if _EXT1_RE.search(stripped):
        return "ext-1"
    return "terminology" if any(marker in stripped for marker in _TERM_MARKERS) else "other"


def _strip_untrusted_extra_leaf(expr: str) -> str | None:
    if "." not in expr:
        return None
    parent = expr.rsplit(".", maxsplit=1)[0]
    return parent if parent else None


def _sanitize_fhirpath_locations(
    issue_str: str,
    resource_type: str | None,
) -> list[str]:
    fhir_types, _, extract_expression = _get_formatter_helpers()
    safe_rt = resource_type if (resource_type and resource_type in fhir_types) else None
    expressions = extract_expression(issue_str, resource_type=safe_rt)
    if not expressions:
        return []
    is_extra_forbidden = (
        "Extra inputs are not permitted" in issue_str or "extra_forbidden" in issue_str
    )
    sanitized: list[str] = []
    for expr in expressions:
        candidate: str | None = _strip_untrusted_extra_leaf(expr) if is_extra_forbidden else expr
        if candidate and _FHIRPATH_LOC_RE.match(candidate):
            sanitized.append(candidate)
    return sanitized


@dataclass(frozen=True, slots=True)
class IssueMetadata:
    """PHI-free structural metadata extracted from validation issues and warnings."""

    issue_codes: tuple[str, ...]
    rule_ids: tuple[str, ...]
    fhirpath_locations: tuple[str, ...]
    per_issue_labels: tuple[tuple[str, str, str], ...]


def extract_issue_metadata(
    issues: Sequence[str],
    warnings: Sequence[str],
    resource_type: str | None,
) -> IssueMetadata:
    """Extract strictly PHI-free issue codes, rule IDs, and structural paths."""
    _, classify_issue_code, _ = _get_formatter_helpers()
    codes: set[str] = set()
    rule_ids: set[str] = set()
    locations: set[str] = set()
    labels: list[tuple[str, str, str]] = []

    for severity, entries in (("error", issues), ("warning", warnings)):
        for raw_msg in entries:
            code = classify_issue_code(raw_msg)
            rule_id = _extract_rule_id(raw_msg)
            if not _RULE_ID_RE.match(rule_id):
                rule_id = "other"
            codes.add(code)
            rule_ids.add(rule_id)
            labels.append((severity, code, rule_id))
            for loc in _sanitize_fhirpath_locations(raw_msg, resource_type):
                locations.add(loc)

    return IssueMetadata(
        issue_codes=tuple(sorted(codes)),
        rule_ids=tuple(sorted(rule_ids)),
        fhirpath_locations=tuple(sorted(locations)),
        per_issue_labels=tuple(labels),
    )


# ---------------------------------------------------------------------------
# 3. Deterministic IG Provenance
# ---------------------------------------------------------------------------


def _canonicalize_digest_value(obj: Any) -> Any:
    """Convert compiled profile/extension dataclasses into deterministic JSON-safe data."""
    if obj is None or isinstance(obj, (str, int, float, bool)):
        return obj
    if is_dataclass(obj) and not isinstance(obj, type):
        return {
            f.name: _canonicalize_digest_value(getattr(obj, f.name))
            for f in fields(obj)
            if f.name != "evaluator"
        }
    if isinstance(obj, Mapping):
        return {str(k): _canonicalize_digest_value(v) for k, v in sorted(obj.items())}
    if isinstance(obj, (set, frozenset)):
        items = [_canonicalize_digest_value(v) for v in obj]
        return sorted(items, key=lambda x: json.dumps(x, separators=(",", ":"), sort_keys=True))
    if isinstance(obj, (list, tuple)):
        return [_canonicalize_digest_value(v) for v in obj]
    return type(obj).__name__


def compute_ig_digest(
    fhir_version: str,
    ig_sources: Sequence[str],
    compiled_profiles: Mapping[str, Any],
    compiled_extensions: Mapping[str, Any],
) -> str:
    """Compute a deterministic SHA-256 hex digest over loaded IGs and compiled rule contents."""
    manifest = {
        "fhir_version": fhir_version,
        "ig_sources": sorted(ig_sources),
        "profiles": [
            {"url": url, "spec": _canonicalize_digest_value(prof)}
            for url, prof in sorted(compiled_profiles.items())
        ],
        "extensions": [
            {"url": url, "spec": _canonicalize_digest_value(ext)}
            for url, ext in sorted(compiled_extensions.items())
        ],
    }
    encoded = json.dumps(manifest, separators=(",", ":"), sort_keys=True).encode("utf-8")
    return hashlib.sha256(encoded).hexdigest()


def build_provenance_extension(
    *,
    version: str,
    fhir_version: str,
    ig_digest: str,
    tx_mode: str,
    request_id: str,
) -> dict[str, Any]:
    """Build a valid FHIR complex Extension recording validation provenance."""
    return {
        "url": PROVENANCE_EXTENSION_URL,
        "extension": [
            {"url": "version", "valueString": version},
            {"url": "fhirVersion", "valueCode": fhir_version},
            {"url": "igDigest", "valueString": ig_digest},
            {"url": "txMode", "valueCode": tx_mode},
            {"url": "requestId", "valueString": request_id},
        ],
    }


def attach_provenance_extension(
    outcome: dict[str, Any],
    provenance_ext: dict[str, Any],
) -> dict[str, Any]:
    """Return a shallow copy of an OperationOutcome with the provenance extension attached."""
    updated = dict(outcome)
    existing = list(updated.get("extension", ()))
    existing.append(provenance_ext)
    updated["extension"] = existing
    return updated


# ---------------------------------------------------------------------------
# 4. PHI-Free Structured Audit Logger
# ---------------------------------------------------------------------------


@dataclass(frozen=True, slots=True)
class AuditLogRecord:
    """Strictly allowlisted, PHI-free audit log record for validation events."""

    timestamp: str
    level: str
    event: str
    trace_id: str
    span_id: str
    request_id: str
    http_method: str
    route: str
    http_status: int
    resource_type: str | None
    profile_urls: tuple[str, ...]
    ig_digest: str
    tx_mode: str
    tx_cache_status: str
    outcome: str
    error_count: int
    warning_count: int
    issue_codes: tuple[str, ...]
    rule_ids: tuple[str, ...]
    fhirpath_locations: tuple[str, ...]
    latency_ms: float

    def to_dict(self) -> dict[str, Any]:
        """Serialize strictly to the PHI-free allowlist schema."""
        return {
            "timestamp": self.timestamp,
            "level": self.level,
            "event": self.event,
            "trace_id": self.trace_id,
            "span_id": self.span_id,
            "request_id": self.request_id,
            "http_method": self.http_method,
            "route": self.route,
            "http_status": self.http_status,
            "resource_type": self.resource_type,
            "profile_urls": list(self.profile_urls),
            "ig_digest": self.ig_digest,
            "tx_mode": self.tx_mode,
            "tx_cache_status": self.tx_cache_status,
            "outcome": self.outcome,
            "error_count": self.error_count,
            "warning_count": self.warning_count,
            "issue_codes": list(self.issue_codes),
            "rule_ids": list(self.rule_ids),
            "fhirpath_locations": list(self.fhirpath_locations),
            "latency_ms": round(self.latency_ms, 3),
        }

    def to_json(self) -> str:
        """Render as a single-line compact JSON string."""
        return json.dumps(self.to_dict(), separators=(",", ":"), ensure_ascii=False)

    def to_text(self) -> str:
        """Render as a single-line human-readable PHI-free log line."""
        rt = self.resource_type or "-"
        return (
            f"{self.timestamp} {self.level} {self.event} "
            f"{self.http_method} {self.route} status={self.http_status} "
            f"resource={rt} outcome={self.outcome} "
            f"errors={self.error_count} warnings={self.warning_count} "
            f"tx={self.tx_cache_status} latency_ms={self.latency_ms:.3f} "
            f"request_id={self.request_id} trace_id={self.trace_id}"
        )


def utc_now_iso() -> str:
    """Return current UTC timestamp in ISO-8601 format with millisecond precision."""
    return datetime.now(timezone.utc).isoformat(timespec="milliseconds").replace("+00:00", "Z")


def resolve_default_log_format() -> str:
    """Resolve default log format from ``FHIRLANCE_LOG_FORMAT`` or fall back to ``text``."""
    env_val = os.environ.get(LOG_FORMAT_ENV, "").strip().lower()
    if env_val in LOG_FORMATS:
        return env_val
    return "text"


class AuditLogger:
    """Thread-safe structured audit logger writing strictly PHI-free records."""

    def __init__(self, log_format: str = "json", stream: TextIO | None = None) -> None:
        if log_format not in LOG_FORMATS:
            raise ValueError(f"Invalid log_format {log_format!r}; expected one of 'json', 'text'")
        self.log_format = log_format
        self._stream: TextIO = stream if stream is not None else sys.stdout
        self._lock = threading.Lock()

    def emit(self, record: AuditLogRecord) -> None:
        """Write a single formatted audit log line."""
        line = record.to_json() if self.log_format == "json" else record.to_text()
        with self._lock:
            self._stream.write(f"{line}\n")
            self._stream.flush()


# ---------------------------------------------------------------------------
# 5. Zero-Dependency Thread-Safe Prometheus Metrics Registry
# ---------------------------------------------------------------------------


def _escape_prom_label(value: str) -> str:
    return value.replace("\\", "\\\\").replace("\n", "\\n").replace('"', '\\"')


def _format_prom_labels(
    label_names: tuple[str, ...],
    label_values: tuple[str, ...],
    extra: tuple[str, str] | None = None,
) -> str:
    parts = [
        f'{name}="{_escape_prom_label(val)}"'
        for name, val in zip(label_names, label_values, strict=True)
    ]
    if extra is not None:
        parts.append(f'{extra[0]}="{_escape_prom_label(extra[1])}"')
    return "{" + ",".join(parts) + "}"


class _PromCounter:
    """Thread-safe Prometheus counter."""

    def __init__(self, name: str, help_text: str, label_names: tuple[str, ...]) -> None:
        self.name = name
        self.help_text = help_text
        self.label_names = label_names
        self._values: dict[tuple[str, ...], int] = {}

    def inc(self, labels: tuple[str, ...], amount: int = 1) -> None:
        self._values[labels] = self._values.get(labels, 0) + amount

    def render(self, out: list[str]) -> None:
        out.append(f"# HELP {self.name} {self.help_text}")
        out.append(f"# TYPE {self.name} counter")
        for label_vals, count in sorted(self._values.items()):
            lbl = _format_prom_labels(self.label_names, label_vals)
            out.append(f"{self.name}{lbl} {count}")


class _PromHistogram:
    """Thread-safe Prometheus histogram."""

    def __init__(
        self,
        name: str,
        help_text: str,
        label_names: tuple[str, ...],
        buckets: tuple[float, ...],
    ) -> None:
        self.name = name
        self.help_text = help_text
        self.label_names = label_names
        self.buckets = buckets
        self._bucket_counts: dict[tuple[str, ...], list[int]] = {}
        self._sums: dict[tuple[str, ...], float] = {}
        self._counts: dict[tuple[str, ...], int] = {}

    def observe(self, labels: tuple[str, ...], value: float) -> None:
        counts = self._bucket_counts.get(labels)
        if counts is None:
            counts = [0] * len(self.buckets)
            self._bucket_counts[labels] = counts
        for idx, upper in enumerate(self.buckets):
            if value <= upper:
                counts[idx] += 1
        self._sums[labels] = self._sums.get(labels, 0.0) + value
        self._counts[labels] = self._counts.get(labels, 0) + 1

    def render(self, out: list[str]) -> None:
        out.append(f"# HELP {self.name} {self.help_text}")
        out.append(f"# TYPE {self.name} histogram")
        for label_vals in sorted(self._counts):
            counts = self._bucket_counts[label_vals]
            for upper, bucket_count in zip(self.buckets, counts, strict=True):
                lbl = _format_prom_labels(self.label_names, label_vals, ("le", f"{upper:g}"))
                out.append(f"{self.name}_bucket{lbl} {bucket_count}")
            inf_lbl = _format_prom_labels(self.label_names, label_vals, ("le", "+Inf"))
            out.append(f"{self.name}_bucket{inf_lbl} {self._counts[label_vals]}")
            base_lbl = _format_prom_labels(self.label_names, label_vals)
            out.append(f"{self.name}_sum{base_lbl} {self._sums[label_vals]:.6f}")
            out.append(f"{self.name}_count{base_lbl} {self._counts[label_vals]}")


class MetricsRegistry:
    """Per-app Prometheus metrics registry with strictly low-cardinality labels."""

    def __init__(self) -> None:
        self._lock = threading.Lock()
        self._validations = _PromCounter(
            "fhirlance_validations_total",
            "Total FHIR validation requests processed.",
            ("endpoint", "resource_type", "outcome", "http_status"),
        )
        self._validation_duration = _PromHistogram(
            "fhirlance_validation_duration_seconds",
            "FHIR validation request duration in seconds.",
            ("endpoint", "resource_type"),
            _VALIDATION_DURATION_BUCKETS,
        )
        self._validation_issues = _PromCounter(
            "fhirlance_validation_issues_total",
            "Total FHIR validation issues and warnings emitted.",
            ("severity", "issue_code", "rule_id"),
        )
        self._tx_lookups = _PromCounter(
            "fhirlance_tx_lookups_total",
            "Total terminology lookups by cache layer and result.",
            ("layer", "result"),
        )
        self._tx_remote_duration = _PromHistogram(
            "fhirlance_tx_remote_duration_seconds",
            "Remote terminology server lookup duration in seconds.",
            ("status",),
            _TX_REMOTE_DURATION_BUCKETS,
        )
        self._body_rejected = _PromCounter(
            "fhirlance_body_rejected_total",
            "Total HTTP requests rejected before validation.",
            ("reason",),
        )

    def record_validation(
        self,
        *,
        endpoint: str,
        resource_type: str | None,
        outcome: str,
        http_status: int,
        duration_seconds: float,
    ) -> None:
        """Record a completed validation or passthrough request."""
        safe_rt = sanitize_resource_type(resource_type)
        with self._lock:
            self._validations.inc((endpoint, safe_rt, outcome, str(http_status)))
            self._validation_duration.observe((endpoint, safe_rt), max(0.0, duration_seconds))

    def record_issues(self, per_issue_labels: Sequence[tuple[str, str, str]]) -> None:
        """Record issue/warning counts by severity, FHIR IssueType code, and rule ID."""
        if not per_issue_labels:
            return
        with self._lock:
            for severity, code, rule_id in per_issue_labels:
                self._validation_issues.inc((severity, code, rule_id))

    def record_tx_lookup(
        self,
        *,
        layer: str,
        result: str,
        duration_seconds: float | None = None,
    ) -> None:
        """Record a terminology lookup and optional remote duration."""
        with self._lock:
            self._tx_lookups.inc((layer, result))
            if layer == "remote" and duration_seconds is not None:
                self._tx_remote_duration.observe((result,), max(0.0, duration_seconds))

    def record_body_rejected(self, reason: str) -> None:
        """Record a pre-validation request rejection."""
        with self._lock:
            self._body_rejected.inc((reason,))

    def render_prometheus(self) -> bytes:
        """Render all registered metrics in Prometheus text exposition format."""
        lines: list[str] = []
        with self._lock:
            self._validations.render(lines)
            self._validation_duration.render(lines)
            self._validation_issues.render(lines)
            self._tx_lookups.render(lines)
            self._tx_remote_duration.render(lines)
            self._body_rejected.render(lines)
        lines.append("")
        return "\n".join(lines).encode("utf-8")


# ---------------------------------------------------------------------------
# 6. Optional OpenTelemetry Tracing Adapter
# ---------------------------------------------------------------------------


def sync_trace_context_with_span(trace_ctx: TraceContext, span: Any) -> TraceContext:
    """Align ``trace_id``/``span_id`` with an active OTel span context when available."""
    if span is None or not hasattr(span, "get_span_context"):
        return trace_ctx
    sc = span.get_span_context()
    raw_trace_id = getattr(sc, "trace_id", 0)
    raw_span_id = getattr(sc, "span_id", 0)
    if (
        isinstance(raw_trace_id, int)
        and isinstance(raw_span_id, int)
        and raw_trace_id > 0
        and raw_span_id > 0
    ):
        return TraceContext(
            trace_id=f"{raw_trace_id:032x}",
            span_id=f"{raw_span_id:016x}",
            parent_span_id=trace_ctx.parent_span_id,
            trace_flags=trace_ctx.trace_flags,
            request_id=trace_ctx.request_id,
        )
    return trace_ctx


class OTelTracerAdapter:
    """Lazy, zero-dependency-by-default OpenTelemetry tracing adapter."""

    def __init__(
        self,
        *,
        otel_endpoint: str | None = None,
        tracer: Any = None,
    ) -> None:
        self._tracer: Any = tracer
        self._provider: Any = None
        self._enabled: bool = tracer is not None
        self._extract_parent: Any = None
        if tracer is None:
            effective_endpoint = otel_endpoint or os.environ.get(OTEL_ENDPOINT_ENV)
            if effective_endpoint:
                self._init_otel_sdk(effective_endpoint, explicit=otel_endpoint is not None)

    @property
    def enabled(self) -> bool:
        """Return True when OpenTelemetry tracing is active."""
        return self._enabled

    def shutdown(self) -> None:
        """Flush and shut down the underlying OpenTelemetry TracerProvider if owned."""
        if self._provider is not None and hasattr(self._provider, "shutdown"):
            self._provider.shutdown()
            self._provider = None

    def _init_otel_sdk(self, endpoint: str, *, explicit: bool) -> None:
        try:
            from opentelemetry import trace as otel_trace  # noqa: PLC0415
            from opentelemetry.exporter.otlp.proto.http.trace_exporter import (  # noqa: PLC0415
                OTLPSpanExporter,
            )
            from opentelemetry.propagate import extract as otel_extract  # noqa: PLC0415
            from opentelemetry.sdk.resources import Resource  # noqa: PLC0415
            from opentelemetry.sdk.trace import TracerProvider  # noqa: PLC0415
            from opentelemetry.sdk.trace.export import BatchSpanProcessor  # noqa: PLC0415
        except ImportError as exc:
            if explicit:
                raise RuntimeError(
                    "OpenTelemetry packages are required for --otel-endpoint. "
                    'Install them with: pip install "fhirlance[otel]"'
                ) from exc
            return

        service_name = os.environ.get(OTEL_SERVICE_NAME_ENV, DEFAULT_OTEL_SERVICE_NAME)
        resource = Resource.create({"service.name": service_name})
        provider = TracerProvider(resource=resource)
        exporter = OTLPSpanExporter(endpoint=endpoint)
        provider.add_span_processor(BatchSpanProcessor(exporter))
        otel_trace.set_tracer_provider(provider)
        self._provider = provider
        self._tracer = otel_trace.get_tracer("fhirlance.server")
        self._extract_parent = otel_extract
        self._enabled = True

    @contextlib.contextmanager
    def start_span(
        self,
        name: str,
        *,
        traceparent: str | None = None,
        attributes: Mapping[str, Any] | None = None,
    ) -> Iterator[Any]:
        """Start an OpenTelemetry span if tracing is enabled, else yield ``None``."""
        if not self._enabled or self._tracer is None:
            yield None
            return

        parent_ctx = None
        if traceparent and self._extract_parent is not None:
            parent_ctx = self._extract_parent({"traceparent": traceparent})

        kwargs: dict[str, Any] = {}
        if parent_ctx is not None:
            kwargs["context"] = parent_ctx
        if attributes:
            kwargs["attributes"] = dict(attributes)

        with self._tracer.start_as_current_span(name, **kwargs) as span:
            yield span


# ---------------------------------------------------------------------------
# 7. Per-Request TX Telemetry ContextVar
# ---------------------------------------------------------------------------


@dataclass(slots=True)
class TxTelemetryContext:
    """Per-request terminology telemetry sink bridged via ``ContextVar``."""

    metrics: MetricsRegistry | None
    tracer: OTelTracerAdapter | None
    tx_mode: str
    saw_remote: bool = False
    saw_l2: bool = False
    saw_l1: bool = False
    saw_local: bool = False
    _lock: threading.Lock = field(default_factory=threading.Lock, repr=False)

    def record_lookup(
        self,
        *,
        layer: str,
        result: str,
        duration_seconds: float | None = None,
    ) -> None:
        """Record a terminology lookup across per-request status and Prometheus metrics."""
        with self._lock:
            if layer == "remote":
                self.saw_remote = True
            elif layer == "l2":
                self.saw_l2 = True
            elif layer == "l1":
                self.saw_l1 = True
            elif layer == "local":
                self.saw_local = True
        if self.metrics is not None:
            self.metrics.record_tx_lookup(
                layer=layer,
                result=result,
                duration_seconds=duration_seconds,
            )

    def cache_status(self) -> str:
        """Return summary TX cache status for the audit log record."""
        with self._lock:
            if self.saw_remote:
                return "remote"
            if self.saw_l2:
                return "l2_hit"
            if self.saw_l1:
                return "l1_hit"
            if self.tx_mode == "off":
                return "none"
            return "local_only"

    @contextlib.contextmanager
    def start_remote_span(self, server: str) -> Iterator[Any]:
        """Start an OTel child span for a remote terminology lookup (PHI-free)."""
        if self.tracer is None or not self.tracer.enabled:
            yield None
            return
        with self.tracer.start_span(
            "fhirlance.tx.remote_validate",
            attributes={
                "fhirlance.tx.layer": "remote",
                "fhirlance.tx.server": server,
            },
        ) as span:
            yield span


_TX_TELEMETRY_VAR: ContextVar[TxTelemetryContext | None] = ContextVar(
    "fhirlance_tx_telemetry",
    default=None,
)


def activate_tx_telemetry(ctx: TxTelemetryContext) -> Token[TxTelemetryContext | None]:
    """Bind a :class:`TxTelemetryContext` to the current execution context."""
    return _TX_TELEMETRY_VAR.set(ctx)


def reset_tx_telemetry(token: Token[TxTelemetryContext | None]) -> None:
    """Restore the previous :class:`TxTelemetryContext`."""
    _TX_TELEMETRY_VAR.reset(token)


def get_tx_telemetry() -> TxTelemetryContext | None:
    """Return the active :class:`TxTelemetryContext`, or ``None`` if outside a request."""
    return _TX_TELEMETRY_VAR.get()


__all__ = [
    "DEFAULT_OTEL_SERVICE_NAME",
    "LOG_FORMATS",
    "LOG_FORMAT_ENV",
    "OTEL_ENDPOINT_ENV",
    "OTEL_SERVICE_NAME_ENV",
    "PROMETHEUS_CONTENT_TYPE",
    "PROVENANCE_EXTENSION_URL",
    "AuditLogRecord",
    "AuditLogger",
    "IssueMetadata",
    "MetricsRegistry",
    "OTelTracerAdapter",
    "TraceContext",
    "TxTelemetryContext",
    "activate_tx_telemetry",
    "attach_provenance_extension",
    "build_provenance_extension",
    "compute_ig_digest",
    "extract_issue_metadata",
    "extract_trace_context",
    "get_tx_telemetry",
    "parse_traceparent",
    "reset_tx_telemetry",
    "resolve_default_log_format",
    "sanitize_profile_urls",
    "sanitize_request_id",
    "sanitize_resource_type",
    "sync_trace_context_with_span",
    "utc_now_iso",
]
