"""Tests for PHI-free observability, structured JSON audit logging, Prometheus, OTel & probes."""

from __future__ import annotations

import asyncio
import builtins
import contextlib
import io
import json
import sys
import time
import types
from collections.abc import Iterator
from pathlib import Path
from typing import Any
from unittest.mock import MagicMock, patch

import pytest

from fhirlance import cli
from fhirlance.observability import (
    LOG_FORMAT_ENV,
    OTEL_ENDPOINT_ENV,
    PROMETHEUS_CONTENT_TYPE,
    PROVENANCE_EXTENSION_URL,
    AuditLogger,
    AuditLogRecord,
    MetricsRegistry,
    OTelTracerAdapter,
    TxTelemetryContext,
    activate_tx_telemetry,
    compute_ig_digest,
    extract_issue_metadata,
    extract_trace_context,
    parse_traceparent,
    reset_tx_telemetry,
    resolve_default_log_format,
    sanitize_profile_urls,
    sanitize_request_id,
    sanitize_resource_type,
)
from fhirlance.resource_validator import validate_resource
from fhirlance.server import FHIRLanceASGIApp, ServeBindOptions, ServerConfig, create_app
from fhirlance.terminology import _L1_CACHE, TxOptions, validate_remote_code

ALLOWLISTED_AUDIT_KEYS = frozenset(
    {
        "timestamp",
        "level",
        "event",
        "trace_id",
        "span_id",
        "request_id",
        "http_method",
        "route",
        "http_status",
        "resource_type",
        "profile_urls",
        "ig_digest",
        "tx_mode",
        "tx_cache_status",
        "outcome",
        "error_count",
        "warning_count",
        "issue_codes",
        "rule_ids",
        "fhirpath_locations",
        "latency_ms",
    }
)


def _asgi_request(
    app: FHIRLanceASGIApp,
    method: str,
    path: str,
    *,
    body: bytes = b"",
    headers: list[tuple[bytes, bytes]] | None = None,
) -> tuple[int, dict[str, str], bytes]:
    raw_path, _, raw_query = path.partition("?")
    messages: list[dict[str, Any]] = [
        {"type": "http.request", "body": body, "more_body": False},
    ]
    msg_iter = iter(messages)

    async def receive() -> dict[str, Any]:
        return next(msg_iter, {"type": "http.disconnect"})

    sent: list[dict[str, Any]] = []

    async def send(message: dict[str, Any]) -> None:
        sent.append(message)

    scope: dict[str, Any] = {
        "type": "http",
        "asgi": {"version": "3.0"},
        "http_version": "1.1",
        "method": method,
        "scheme": "http",
        "path": raw_path,
        "raw_path": raw_path.encode("ascii"),
        "query_string": raw_query.encode("ascii"),
        "headers": headers or [],
    }
    asyncio.run(app(scope, receive, send))
    start = next(m for m in sent if m["type"] == "http.response.start")
    resp_headers = {k.decode("latin-1").lower(): v.decode("latin-1") for k, v in start["headers"]}
    resp_body = b"".join(m.get("body", b"") for m in sent if m["type"] == "http.response.body")
    return int(start["status"]), resp_headers, resp_body


class _RecordingSpan:
    def __init__(self, name: str, attributes: dict[str, Any]) -> None:
        self.name = name
        self.attributes: dict[str, Any] = dict(attributes)

    def set_attribute(self, key: str, value: Any) -> None:
        self.attributes[key] = value


class _RecordingTracer:
    def __init__(self) -> None:
        self.spans: list[_RecordingSpan] = []

    @contextlib.contextmanager
    def start_as_current_span(
        self,
        name: str,
        *,
        attributes: dict[str, Any] | None = None,
        **_kwargs: Any,
    ) -> Iterator[_RecordingSpan]:
        span = _RecordingSpan(name, attributes or {})
        self.spans.append(span)
        yield span


# ---------------------------------------------------------------------------
# OBS-1: PHI-Free Telemetry Boundary (Logs, OTel Spans, /metrics)
# ---------------------------------------------------------------------------


def _build_phi_patient(
    phi_hcn: str,
    phi_dob: str,
    phi_name: str,
    phi_gender: str,
    phi_display: str,
) -> dict[str, Any]:
    return {
        "resourceType": "Patient",
        "id": f"pat-{phi_hcn}",
        "meta": {"profile": [f"https://ehr.hospital.ca/Patient/{phi_hcn}"]},
        "identifier": [{"system": "https://health.ontario.ca/hcn", "value": phi_hcn}],
        "name": [{"family": phi_name, "given": ["Evelyn"]}],
        "birthDate": phi_dob,
        "gender": phi_gender,
        "maritalStatus": {
            "coding": [
                {
                    "system": "http://terminology.hl7.org/CodeSystem/v3-MaritalStatus",
                    "code": "M",
                    "display": phi_display,
                }
            ]
        },
        f"extra_{phi_hcn}": "unexpected",
        f"extra_{phi_name}": "unexpected",
    }


def _assert_no_phi(text: str, tokens: tuple[str, ...]) -> None:
    for token in tokens:
        assert token not in text


def test_phi_present_in_operation_outcome_but_never_in_telemetry() -> None:
    """Synthetic PHI appears in OperationOutcome.diagnostics for remediation, never in telemetry."""
    phi_hcn = "9876543210AB"
    phi_dob = "1984-07-19"
    phi_name = "Evelyn-Marie-Thorne"
    phi_gender = f"Invariant[{phi_hcn}]"
    phi_display = f"SecretDiagnosis-{phi_name}"
    phi_tokens = (phi_hcn, phi_dob, phi_name, phi_gender, phi_display)
    invalid_patient = _build_phi_patient(phi_hcn, phi_dob, phi_name, phi_gender, phi_display)

    json_buf = io.StringIO()
    tracer = _RecordingTracer()
    app = create_app(
        ServerConfig(log_format="json", best_practice=True),
        log_stream=json_buf,
        otel_tracer=tracer,
    )

    status, _, resp_body = _asgi_request(
        app, "POST", "/$validate", body=json.dumps(invalid_patient).encode("utf-8")
    )
    assert status == 200
    outcome = json.loads(resp_body.decode("utf-8"))
    all_diagnostics = " ".join(i.get("diagnostics", "") for i in outcome["issue"])
    assert phi_hcn in all_diagnostics
    assert phi_name in all_diagnostics

    log_lines = [line for line in json_buf.getvalue().splitlines() if line.strip()]
    assert len(log_lines) == 1
    log_obj = json.loads(log_lines[0])
    assert set(log_obj.keys()) == ALLOWLISTED_AUDIT_KEYS
    assert log_obj["resource_type"] == "Patient"
    assert log_obj["outcome"] == "fail"
    assert log_obj["profile_urls"] == ["<unknown>"]
    assert "structural" in log_obj["rule_ids"]
    _assert_no_phi(log_lines[0], phi_tokens)
    _assert_no_phi(json.dumps(tracer.spans[0].attributes), phi_tokens)

    m_status, m_headers, m_body = _asgi_request(app, "GET", "/metrics")
    assert m_status == 200
    assert m_headers["content-type"] == PROMETHEUS_CONTENT_TYPE.decode("ascii")
    _assert_no_phi(m_body.decode("utf-8"), phi_tokens)

    malformed = f'{{"resourceType":"Patient","name":"{phi_name}"'.encode()
    assert _asgi_request(app, "POST", "/filter", body=malformed)[0] == 400
    _assert_no_phi(json_buf.getvalue(), phi_tokens)


def test_text_log_format_and_env_resolution(monkeypatch: pytest.MonkeyPatch) -> None:
    buf = io.StringIO()
    app = create_app(ServerConfig(log_format="text"), log_stream=buf)
    patient = {"resourceType": "Patient", "active": True, "gender": "female"}
    status, _, _ = _asgi_request(app, "POST", "/filter", body=json.dumps(patient).encode("utf-8"))
    assert status == 204
    line = buf.getvalue().strip()
    assert "validation_completed POST /filter status=204 resource=Patient outcome=pass" in line

    monkeypatch.setenv(LOG_FORMAT_ENV, "json")
    assert resolve_default_log_format() == "json"
    monkeypatch.setenv(LOG_FORMAT_ENV, "invalid-fmt")
    assert resolve_default_log_format() == "text"
    monkeypatch.delenv(LOG_FORMAT_ENV, raising=False)
    assert resolve_default_log_format() == "text"

    with pytest.raises(ValueError, match="Invalid log_format"):
        AuditLogger(log_format="xml")


# ---------------------------------------------------------------------------
# OBS-1: Correlation (W3C traceparent & X-Request-Id) & Sanitization Helpers
# ---------------------------------------------------------------------------


def test_traceparent_and_request_id_propagation() -> None:
    incoming_trace_id = "4bf92f3577b34da6a3ce929d0e0e4736"
    incoming_parent = "00f067aa0ba902b7"
    incoming_tp = f"00-{incoming_trace_id}-{incoming_parent}-01"
    incoming_req_id = "req-ontario-hie-001"

    buf = io.StringIO()
    app = create_app(ServerConfig(log_format="json"), log_stream=buf)
    patient = {"resourceType": "Patient", "active": True}
    status, headers, _ = _asgi_request(
        app,
        "POST",
        "/$validate",
        body=json.dumps(patient).encode("utf-8"),
        headers=[
            (b"traceparent", incoming_tp.encode("ascii")),
            (b"x-request-id", incoming_req_id.encode("ascii")),
        ],
    )
    assert status == 200
    assert headers["x-request-id"] == incoming_req_id
    parsed_resp_tp = parse_traceparent(headers["traceparent"])
    assert parsed_resp_tp is not None
    assert parsed_resp_tp[0] == incoming_trace_id
    assert parsed_resp_tp[1] != incoming_parent

    record = json.loads(buf.getvalue().strip())
    assert record["trace_id"] == incoming_trace_id
    assert record["span_id"] == parsed_resp_tp[1]
    assert record["request_id"] == incoming_req_id


def test_traceparent_and_sanitization_edge_cases() -> None:
    assert parse_traceparent(None) is None
    assert parse_traceparent("not-a-traceparent") is None
    assert parse_traceparent("ff-4bf92f3577b34da6a3ce929d0e0e4736-00f067aa0ba902b7-01") is None
    assert parse_traceparent(f"00-{'0' * 32}-00f067aa0ba902b7-01") is None
    assert parse_traceparent(f"00-4bf92f3577b34da6a3ce929d0e0e4736-{'0' * 16}-01") is None

    # Unsafe X-Request-Id with CRLF / spaces falls back to UUIDv4
    generated = sanitize_request_id("bad\r\nheader injection")
    assert "\r" not in generated
    assert len(generated) == 36
    assert sanitize_request_id("valid-req_123") == "valid-req_123"

    ctx = extract_trace_context(None, "garbage")
    assert ctx.parent_span_id is None
    assert len(ctx.trace_id) == 32
    assert len(ctx.span_id) == 16

    assert sanitize_resource_type("Patient") == "Patient"
    assert sanitize_resource_type("Patient/9876543210AB") == "unknown"
    assert sanitize_resource_type(None) == "unknown"

    urls = sanitize_profile_urls(
        [
            "http://hl7.org/fhir/us/core/StructureDefinition/us-core-patient",
            "http://hl7.org/fhir/us/core/StructureDefinition/us-core-patient",
            "https://example.org/profile?phi=secret",
            "not-a-url",
        ]
    )
    assert urls == ("http://hl7.org/fhir/us/core/StructureDefinition/us-core-patient",)


def test_extract_issue_metadata_all_categories() -> None:
    issues = [
        "Structural[Patient.gender]: Input should be 'male'",
        "Invariant[pat-1] Patient.contact: SHALL have name or telecom",
        "Extension violates ext-1: must have value or extension",
        "Profile[us-core]: 'Patient.identifier' missing required element",
        "Profile[us-core]: MustSupport element 'Patient.name' missing",
        "Terminology[Patient.gender]: code 'x' not in required ValueSet 'http://example'",
        "Unclassified generic error",
    ]
    warnings = ["Invariant[dom-6] Patient: A resource should have narrative for robust management"]
    meta = extract_issue_metadata(issues, warnings, "Patient")
    assert "pat-1" in meta.rule_ids
    assert "dom-6" in meta.rule_ids
    assert "ext-1" in meta.rule_ids
    assert "structural" in meta.rule_ids
    assert "must-support" in meta.rule_ids
    assert "profile" in meta.rule_ids
    assert "terminology" in meta.rule_ids
    assert "other" in meta.rule_ids
    assert "Patient.gender" in meta.fhirpath_locations
    assert len(meta.per_issue_labels) == len(issues) + len(warnings)


# ---------------------------------------------------------------------------
# OBS-2: Prometheus /metrics, TX Telemetry & OpenTelemetry
# ---------------------------------------------------------------------------


def test_prometheus_metrics_scrape_and_all_counters() -> None:
    buf = io.StringIO()
    app = create_app(
        ServerConfig(log_format="json", max_body_bytes=512, best_practice=True),
        log_stream=buf,
    )

    valid_pat = json.dumps({"resourceType": "Patient", "active": True, "gender": "female"}).encode()
    assert _asgi_request(app, "POST", "/filter", body=valid_pat)[0] == 204
    assert _asgi_request(app, "GET", "/filter")[0] == 204
    invalid_pat = json.dumps({"resourceType": "Patient", "gender": "bad"}).encode()
    assert _asgi_request(app, "POST", "/Patient/$validate", body=invalid_pat)[0] == 200
    assert _asgi_request(app, "POST", "/filter", body=b"x" * 600)[0] == 413
    assert _asgi_request(app, "POST", "/filter", body=b"{not-json")[0] == 400
    assert _asgi_request(app, "PATCH", "/filter")[0] == 405
    assert _asgi_request(app, "GET", "/$validate")[0] == 405
    assert _asgi_request(app, "GET", "/Patient/$validate")[0] == 405

    t0 = time.perf_counter()
    st, headers, body = _asgi_request(app, "GET", "/metrics")
    assert st == 200
    assert headers["content-type"] == PROMETHEUS_CONTENT_TYPE.decode("ascii")
    assert (time.perf_counter() - t0) * 1000.0 < 50.0

    t_render = time.perf_counter()
    raw = app.metrics.render_prometheus()
    assert (time.perf_counter() - t_render) * 1000.0 < 2.0
    text = raw.decode("utf-8")

    expected_lines = (
        'fhirlance_validations_total{endpoint="filter",resource_type="Patient",'
        'outcome="pass",http_status="204"} 1',
        'fhirlance_validations_total{endpoint="filter",resource_type="unknown",'
        'outcome="passthrough",http_status="204"} 1',
        'fhirlance_validations_total{endpoint="type_validate",resource_type="Patient",'
        'outcome="fail",http_status="200"} 1',
        'fhirlance_validation_duration_seconds_count{endpoint="filter",resource_type="Patient"} 1',
        "fhirlance_validation_issues_total{",
        'fhirlance_body_rejected_total{reason="too_large"} 1',
        'fhirlance_body_rejected_total{reason="malformed_json"} 1',
        'fhirlance_body_rejected_total{reason="unsupported_method"} 3',
    )
    for expected in expected_lines:
        assert expected in text

    head_st, head_h, head_b = _asgi_request(app, "HEAD", "/metrics")
    assert head_st == 200
    assert head_b == b""
    assert int(head_h["content-length"]) == len(body)
    assert _asgi_request(app, "POST", "/metrics")[0] == 405


def _run_tx_lookup_with_ctx(
    metrics: MetricsRegistry,
    adapter: OTelTracerAdapter,
    opts: TxOptions,
    code: str,
) -> tuple[bool | None, str]:
    ctx = TxTelemetryContext(metrics=metrics, tracer=adapter, tx_mode="remote")
    tok = activate_tx_telemetry(ctx)
    try:
        res, _ = validate_remote_code(options=opts, system="http://loinc.org", code=code)
        return res, ctx.cache_status()
    finally:
        reset_tx_telemetry(tok)


def test_tx_telemetry_l1_l2_remote_and_otel_child_span(tmp_path: Path) -> None:
    metrics = MetricsRegistry()
    tracer = _RecordingTracer()
    adapter = OTelTracerAdapter(tracer=tracer)
    opts = TxOptions(
        mode="remote",
        server="https://tx.example.org/r4",
        cache_path=tmp_path / "tx-cache.sqlite",
    )
    cache_key = (opts.server, "http://loinc.org", "29463-7", "")
    _L1_CACHE.pop(cache_key, None)

    try:
        with patch("fhirlance.terminology._execute_remote_call", return_value=(True, None)):
            res, status = _run_tx_lookup_with_ctx(metrics, adapter, opts, "29463-7")
            assert (res, status) == (True, "remote")

        remote_span = next(s for s in tracer.spans if s.name == "fhirlance.tx.remote_validate")
        assert remote_span.attributes["fhirlance.tx.result"] == "valid"
        assert "29463-7" not in json.dumps(remote_span.attributes)

        assert _run_tx_lookup_with_ctx(metrics, adapter, opts, "29463-7") == (True, "l1_hit")

        _L1_CACHE.pop(cache_key, None)
        assert _run_tx_lookup_with_ctx(metrics, adapter, opts, "29463-7") == (True, "l2_hit")

        with patch(
            "fhirlance.terminology._execute_remote_call",
            return_value=(None, "Terminology server unreachable: timed out"),
        ):
            assert _run_tx_lookup_with_ctx(metrics, adapter, opts, "timeout-code")[0] is None
    finally:
        _L1_CACHE.pop(cache_key, None)

    prom = metrics.render_prometheus().decode("utf-8")
    assert 'fhirlance_tx_lookups_total{layer="remote",result="valid"} 1' in prom
    assert 'fhirlance_tx_lookups_total{layer="l1",result="valid"} 1' in prom
    assert 'fhirlance_tx_lookups_total{layer="l2",result="valid"} 1' in prom
    assert 'fhirlance_tx_lookups_total{layer="remote",result="timeout"} 1' in prom
    assert 'fhirlance_tx_remote_duration_seconds_count{status="valid"} 1' in prom
    assert 'fhirlance_tx_remote_duration_seconds_count{status="timeout"} 1' in prom
    assert TxTelemetryContext(metrics=None, tracer=None, tx_mode="off").cache_status() == "none"
    assert (
        TxTelemetryContext(metrics=None, tracer=None, tx_mode="local").cache_status()
        == "local_only"
    )


def _build_fake_otel_modules(
    fake_tracer: _RecordingTracer,
    extracted_carriers: list[dict[str, str]],
) -> dict[str, types.ModuleType]:
    otel_mod = types.ModuleType("opentelemetry")
    trace_mod = types.ModuleType("opentelemetry.trace")
    trace_mod.set_tracer_provider = MagicMock()  # type: ignore[attr-defined]
    trace_mod.get_tracer = MagicMock(return_value=fake_tracer)  # type: ignore[attr-defined]
    otel_mod.trace = trace_mod  # type: ignore[attr-defined]

    prop_mod = types.ModuleType("opentelemetry.propagate")

    def _fake_extract(carrier: dict[str, str]) -> dict[str, str]:
        extracted_carriers.append(carrier)
        return carrier

    prop_mod.extract = _fake_extract  # type: ignore[attr-defined]

    sdk_res = types.ModuleType("opentelemetry.sdk.resources")
    sdk_res.Resource = MagicMock()  # type: ignore[attr-defined]
    sdk_trace = types.ModuleType("opentelemetry.sdk.trace")
    sdk_trace.TracerProvider = MagicMock()  # type: ignore[attr-defined]
    sdk_exp = types.ModuleType("opentelemetry.sdk.trace.export")
    sdk_exp.BatchSpanProcessor = MagicMock()  # type: ignore[attr-defined]
    otlp_mod = types.ModuleType("opentelemetry.exporter.otlp.proto.http.trace_exporter")
    otlp_mod.OTLPSpanExporter = MagicMock()  # type: ignore[attr-defined]

    return {
        "opentelemetry": otel_mod,
        "opentelemetry.trace": trace_mod,
        "opentelemetry.propagate": prop_mod,
        "opentelemetry.sdk": types.ModuleType("opentelemetry.sdk"),
        "opentelemetry.sdk.resources": sdk_res,
        "opentelemetry.sdk.trace": sdk_trace,
        "opentelemetry.sdk.trace.export": sdk_exp,
        "opentelemetry.exporter": types.ModuleType("opentelemetry.exporter"),
        "opentelemetry.exporter.otlp": types.ModuleType("opentelemetry.exporter.otlp"),
        "opentelemetry.exporter.otlp.proto": types.ModuleType("opentelemetry.exporter.otlp.proto"),
        "opentelemetry.exporter.otlp.proto.http": types.ModuleType(
            "opentelemetry.exporter.otlp.proto.http"
        ),
        "opentelemetry.exporter.otlp.proto.http.trace_exporter": otlp_mod,
    }


def test_otel_adapter_missing_dep_and_mocked_sdk(monkeypatch: pytest.MonkeyPatch) -> None:
    real_import = builtins.__import__

    def _block_otel(name: str, *args: Any, **kwargs: Any) -> Any:
        if name.startswith("opentelemetry"):
            raise ImportError("No module named 'opentelemetry'")
        return real_import(name, *args, **kwargs)

    with patch("builtins.__import__", side_effect=_block_otel):
        with pytest.raises(RuntimeError, match=r"fhirlance\[otel\]"):
            OTelTracerAdapter(otel_endpoint="http://localhost:4318/v1/traces")

        monkeypatch.setenv(OTEL_ENDPOINT_ENV, "http://localhost:4318/v1/traces")
        adapter = OTelTracerAdapter()
        assert adapter.enabled is False
        with adapter.start_span("noop") as sp:
            assert sp is None

    fake_tracer = _RecordingTracer()
    extracted_carriers: list[dict[str, str]] = []
    with patch.dict(sys.modules, _build_fake_otel_modules(fake_tracer, extracted_carriers)):
        sdk_adapter = OTelTracerAdapter(otel_endpoint="http://otel:4318/v1/traces")
        assert sdk_adapter.enabled is True
        tp = "00-4bf92f3577b34da6a3ce929d0e0e4736-00f067aa0ba902b7-01"
        with sdk_adapter.start_span("fhirlance.validate", traceparent=tp, attributes={"k": "v"}):
            pass
        assert extracted_carriers == [{"traceparent": tp}]
        assert len(fake_tracer.spans) == 1


# ---------------------------------------------------------------------------
# OBS-3: Deterministic Provenance Headers, Extension & /livez / /readyz Probes
# ---------------------------------------------------------------------------


def test_provenance_headers_extension_and_ig_digest() -> None:
    app_r4_a = create_app(ServerConfig(include_provenance_extension=True))
    app_r4_b = create_app(ServerConfig(include_provenance_extension=True))
    app_r5 = create_app(ServerConfig(fhir_version="r5"))

    assert len(app_r4_a.ig_digest) == 64
    assert app_r4_a.ig_digest == app_r4_b.ig_digest
    assert app_r4_a.ig_digest != app_r5.ig_digest

    # Valid /$validate returns provenance headers + valid FHIR provenance extension
    valid_pat = json.dumps({"resourceType": "Patient", "active": True}).encode()
    st, headers, body = _asgi_request(app_r4_a, "POST", "/$validate", body=valid_pat)
    assert st == 200
    assert headers["x-fhirlance-version"] == "1.0.0"
    assert headers["x-fhirlance-ig-digest"] == app_r4_a.ig_digest
    assert headers["x-fhirlance-tx-mode"] == "local"
    assert headers["x-request-id"]

    outcome = json.loads(body.decode("utf-8"))
    assert validate_resource(outcome) == []
    exts = outcome.get("extension", [])
    assert len(exts) == 1
    assert exts[0]["url"] == PROVENANCE_EXTENSION_URL
    sub = {e["url"]: e.get("valueString") or e.get("valueCode") for e in exts[0]["extension"]}
    assert sub["version"] == "1.0.0"
    assert sub["fhirVersion"] == "r4"
    assert sub["igDigest"] == app_r4_a.ig_digest
    assert sub["txMode"] == "local"
    assert sub["requestId"] == headers["x-request-id"]

    # Invalid /filter returns 422 with provenance extension & headers
    bad_pat = json.dumps({"resourceType": "Patient", "gender": "invalid"}).encode()
    st422, h422, b422 = _asgi_request(app_r4_a, "POST", "/filter", body=bad_pat)
    assert st422 == 422
    assert h422["x-fhirlance-ig-digest"] == app_r4_a.ig_digest
    oo422 = json.loads(b422.decode("utf-8"))
    assert validate_resource(oo422) == []
    assert oo422["extension"][0]["url"] == PROVENANCE_EXTENSION_URL


def test_split_livez_readyz_and_healthz_probes() -> None:
    app = create_app()

    # /livez GET & HEAD
    st_live, _, b_live = _asgi_request(app, "GET", "/livez")
    assert st_live == 200
    assert json.loads(b_live) == {"status": "alive", "version": "1.0.0"}
    assert _asgi_request(app, "HEAD", "/livez")[0] == 200

    # /readyz GET & HEAD when ready
    st_ready, _, b_ready = _asgi_request(app, "GET", "/readyz")
    assert st_ready == 200
    ready_data = json.loads(b_ready)
    assert ready_data["status"] == "ready"
    assert ready_data["ig_digest"] == app.ig_digest
    assert _asgi_request(app, "HEAD", "/readyz")[0] == 200

    # /readyz returns 503 when not ready
    app._ready = False
    st_unready, _, b_unready = _asgi_request(app, "GET", "/readyz")
    assert st_unready == 503
    assert json.loads(b_unready)["status"] == "not_ready"

    # /healthz backward compatibility + ig_digest
    st_hz, _, b_hz = _asgi_request(app, "GET", "/healthz")
    assert st_hz == 200
    hz = json.loads(b_hz)
    assert hz["status"] == "ok"
    assert hz["ig_digest"] == app.ig_digest

    # /igs includes ig_digest
    st_igs, _, b_igs = _asgi_request(app, "GET", "/igs")
    assert st_igs == 200
    assert json.loads(b_igs)["ig_digest"] == app.ig_digest


def test_server_config_serialization_and_cli_flags() -> None:
    cfg = ServerConfig(
        log_format="json",
        otel_endpoint="http://otel:4318/v1/traces",
        include_provenance_extension=True,
    )
    restored = ServerConfig.from_json(cfg.to_json())
    assert restored == cfg

    with pytest.raises(ValueError, match="Invalid log_format"):
        ServerConfig(log_format="yaml").validate()

    with pytest.raises(TypeError, match="otel_endpoint"):
        ServerConfig.from_json(json.dumps({"otel_endpoint": 123}))

    captured: list[tuple[ServerConfig, ServeBindOptions]] = []

    def _fake_run(c: ServerConfig, b: ServeBindOptions) -> None:
        captured.append((c, b))

    with patch("fhirlance.cli.run_server", side_effect=_fake_run):
        rc = cli.main(
            [
                "serve",
                "--log-format",
                "json",
                "--otel-endpoint",
                "http://otel:4318/v1/traces",
                "--include-provenance-extension",
            ]
        )
    assert rc == 0
    assert captured[0][0].log_format == "json"
    assert captured[0][0].otel_endpoint == "http://otel:4318/v1/traces"
    assert captured[0][0].include_provenance_extension is True


def test_compute_ig_digest_and_audit_record_serialization() -> None:
    from fhirlance.profile_engine import CompiledProfile, PathRule  # noqa: PLC0415

    prof_a = CompiledProfile(
        base_type="Patient",
        required=(PathRule(path="name", parts=("name",)),),
        forbidden=(),
        max_one=(),
        fixed=(),
        pattern=(),
        type_narrowing=(),
        target_types=(),
        bindings=(),
        slices=(),
    )
    prof_b = CompiledProfile(
        base_type="Patient",
        required=(PathRule(path="identifier", parts=("identifier",)),),
        forbidden=(),
        max_one=(),
        fixed=(),
        pattern=(),
        type_narrowing=(),
        target_types=(),
        bindings=(),
        slices=(),
    )
    d1 = compute_ig_digest("r4", (), {"http://example.org/p": prof_a}, {})
    d2 = compute_ig_digest("r4", (), {"http://example.org/p": prof_b}, {})
    assert d1 != d2
    rec = AuditLogRecord(
        timestamp="2026-12-09T12:00:00.000Z",
        level="INFO",
        event="validation_completed",
        trace_id="a" * 32,
        span_id="b" * 16,
        request_id="req-1",
        http_method="POST",
        route="/$validate",
        http_status=200,
        resource_type="Patient",
        profile_urls=(),
        ig_digest=d1,
        tx_mode="local",
        tx_cache_status="local_only",
        outcome="pass",
        error_count=0,
        warning_count=0,
        issue_codes=(),
        rule_ids=(),
        fhirpath_locations=(),
        latency_ms=0.1234,
    )
    assert rec.to_dict()["latency_ms"] == 0.123
    assert json.loads(rec.to_json()) == rec.to_dict()


def test_otel_span_context_sync_and_lifespan_shutdown() -> None:
    fixed_trace_id = 0x11223344556677889900AABBCCDDEEFF
    fixed_span_id = 0x0102030405060708

    class _CtxSpan(_RecordingSpan):
        def get_span_context(self) -> Any:
            return types.SimpleNamespace(trace_id=fixed_trace_id, span_id=fixed_span_id)

    class _CtxTracer(_RecordingTracer):
        @contextlib.contextmanager
        def start_as_current_span(
            self,
            name: str,
            *,
            attributes: dict[str, Any] | None = None,
            **_kwargs: Any,
        ) -> Iterator[_CtxSpan]:
            span = _CtxSpan(name, attributes or {})
            self.spans.append(span)
            yield span

    buf = io.StringIO()
    app = create_app(ServerConfig(log_format="json"), log_stream=buf, otel_tracer=_CtxTracer())
    app.tracer._provider = MagicMock()
    pat = json.dumps({"resourceType": "Patient", "active": True}).encode()
    st, headers, _ = _asgi_request(app, "POST", "/$validate", body=pat)
    assert st == 200
    assert headers["traceparent"] == f"00-{fixed_trace_id:032x}-{fixed_span_id:016x}-01"
    log_obj = json.loads(buf.getvalue().strip())
    assert log_obj["trace_id"] == f"{fixed_trace_id:032x}"
    assert log_obj["span_id"] == f"{fixed_span_id:016x}"

    # Lifespan shutdown flips /readyz to 503 and shuts down OTel provider
    events = iter([{"type": "lifespan.startup"}, {"type": "lifespan.shutdown"}])
    sent: list[dict[str, Any]] = []

    async def _send(msg: dict[str, Any]) -> None:
        sent.append(msg)

    async def _run_lifespan() -> None:
        await app({"type": "lifespan"}, lambda: asyncio.sleep(0, next(events)), _send)

    asyncio.run(_run_lifespan())
    assert [m["type"] for m in sent] == ["lifespan.startup.complete", "lifespan.shutdown.complete"]
    assert _asgi_request(app, "GET", "/readyz")[0] == 503
    app.tracer._provider = None
