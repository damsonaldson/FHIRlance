"""Raw ASGI 3.0 HTTP/UDS validation daemon for ``fhirlance serve``."""

from __future__ import annotations

import asyncio
import json
import os
import stat
from collections.abc import Awaitable, Callable
from dataclasses import dataclass
from typing import TYPE_CHECKING, Any
from urllib.parse import parse_qsl

from fhirlance.dataset import loads_strict_json
from fhirlance.formatters import issues_to_operation_outcome
from fhirlance.ig_loader import load_compiled_ig_bundle, resolve_effective_fhir_version
from fhirlance.resource_validator import validate_resource
from fhirlance.terminology import TxOptions, parse_tx_options
from fhirlance.versions import (
    FhirVersion,
    FhirVersionBundle,
    get_compiled_extensions,
    get_compiled_profiles,
    get_version_bundle,
    normalize_fhir_version,
)

if TYPE_CHECKING:
    from fhirlance.extensions import CompiledExtension
    from fhirlance.profile_engine import CompiledProfile

DEFAULT_HOST = "127.0.0.1"
DEFAULT_PORT = 8080
DEFAULT_WORKERS = 1
DEFAULT_MAX_BODY_BYTES = 16 * 1024 * 1024
SERVE_CONFIG_ENV = "FHIRLANCE_SERVE_CONFIG"

_FHIR_JSON_CONTENT_TYPE = b"application/fhir+json; charset=utf-8"
_JSON_CONTENT_TYPE = b"application/json; charset=utf-8"
_FILTER_VALIDATE_METHODS = frozenset({"POST", "PUT"})
_FILTER_PASSTHROUGH_METHODS = frozenset({"GET", "HEAD", "OPTIONS", "DELETE"})
_UNKNOWN_PROFILE_MODES = frozenset({"ignore", "warning", "error"})
_MIN_PORT = 1
_MAX_PORT = 65535
_VALIDATE_SUFFIX = "/$validate"
_MIN_TYPE_VALIDATE_SLASHES = 2
_VERSION = "1.0.0"

Scope = dict[str, Any]
Message = dict[str, Any]
Receive = Callable[[], Awaitable[Message]]
Send = Callable[[Message], Awaitable[None]]


class _BodyTooLargeError(Exception):
    """Raised when an HTTP request body exceeds ``max_body_bytes``."""


class _ClientDisconnectedError(Exception):
    """Raised when the ASGI client disconnects before sending the full body."""


class _BadRequestError(Exception):
    """Raised when an HTTP request body or wrapper cannot be parsed."""


def _require_str(data: dict[str, Any], key: str, default: str) -> str:
    val = data.get(key, default)
    if not isinstance(val, str):
        raise TypeError(f"ServerConfig '{key}' must be a string")
    return val


def _require_bool(data: dict[str, Any], key: str, default: bool) -> bool:
    val = data.get(key, default)
    if not isinstance(val, bool):
        raise TypeError(f"ServerConfig '{key}' must be a boolean")
    return val


@dataclass(frozen=True, slots=True)
class ServerConfig:
    """Immutable validation configuration for ``fhirlance serve``."""

    ig_sources: tuple[str, ...] = ()
    tx: str = "local"
    strict_extensible: bool = False
    best_practice: bool = False
    enforce_must_support: bool = False
    unknown_profile: str = "ignore"
    max_body_bytes: int = DEFAULT_MAX_BODY_BYTES
    fhir_version: str | None = None

    def validate(self) -> TxOptions:
        """Validate configuration invariants and return parsed ``TxOptions``."""
        if self.max_body_bytes < 1:
            raise ValueError("--max-body-bytes must be >= 1")
        if self.unknown_profile not in _UNKNOWN_PROFILE_MODES:
            raise ValueError(
                f"Invalid unknown_profile mode {self.unknown_profile!r}; "
                "expected one of 'ignore', 'warning', 'error'"
            )
        effective_ver = normalize_fhir_version(self.fhir_version)
        return parse_tx_options(
            self.tx,
            strict_extensible=self.strict_extensible,
            fhir_version=effective_ver,
        )

    def to_json(self) -> str:
        """Serialize configuration to JSON for multi-worker process handoff."""
        return json.dumps(
            {
                "ig_sources": list(self.ig_sources),
                "tx": self.tx,
                "strict_extensible": self.strict_extensible,
                "best_practice": self.best_practice,
                "enforce_must_support": self.enforce_must_support,
                "unknown_profile": self.unknown_profile,
                "max_body_bytes": self.max_body_bytes,
                "fhir_version": self.fhir_version,
            }
        )

    @classmethod
    def from_json(cls, raw: str) -> ServerConfig:
        """Deserialize configuration from JSON produced by :meth:`to_json`."""
        data = json.loads(raw)
        if not isinstance(data, dict):
            raise TypeError("ServerConfig JSON must be an object")
        raw_igs = data.get("ig_sources", [])
        if not isinstance(raw_igs, list) or not all(isinstance(s, str) for s in raw_igs):
            raise TypeError("ServerConfig 'ig_sources' must be a list of strings")
        max_bytes = data.get("max_body_bytes", DEFAULT_MAX_BODY_BYTES)
        if isinstance(max_bytes, bool) or not isinstance(max_bytes, int):
            raise TypeError("ServerConfig 'max_body_bytes' must be an integer")
        raw_ver = data.get("fhir_version")
        if raw_ver is not None and not isinstance(raw_ver, str):
            raise TypeError("ServerConfig 'fhir_version' must be a string or null")
        return cls(
            ig_sources=tuple(raw_igs),
            tx=_require_str(data, "tx", "local"),
            strict_extensible=_require_bool(data, "strict_extensible", False),
            best_practice=_require_bool(data, "best_practice", False),
            enforce_must_support=_require_bool(data, "enforce_must_support", False),
            unknown_profile=_require_str(data, "unknown_profile", "ignore"),
            max_body_bytes=max_bytes,
            fhir_version=raw_ver,
        )


@dataclass(frozen=True, slots=True)
class ServeBindOptions:
    """Network/socket binding and worker pool options for ``run_server``."""

    host: str = DEFAULT_HOST
    port: int = DEFAULT_PORT
    uds: str | None = None
    workers: int = DEFAULT_WORKERS

    def validate(self) -> None:
        """Validate socket/port and worker count options."""
        if self.workers < 1:
            raise ValueError("--workers must be >= 1")
        if self.uds is not None:
            if not self.uds.strip():
                raise ValueError("--uds path must not be empty")
            return
        if not (_MIN_PORT <= self.port <= _MAX_PORT):
            raise ValueError(f"--port must be between {_MIN_PORT} and {_MAX_PORT}")


@dataclass(frozen=True, slots=True)
class ValidationOutcome:
    """Result of validating a single FHIR resource or Bundle payload."""

    issues: list[str]
    warnings: list[str]
    resource_type: str | None
    resource_id: str | None


def _encode_json_bytes(payload: Any) -> bytes:
    return json.dumps(payload, separators=(",", ":"), ensure_ascii=False).encode("utf-8")


def _make_error_outcome(code: str, diagnostics: str) -> dict[str, Any]:
    return {
        "resourceType": "OperationOutcome",
        "issue": [
            {
                "severity": "error",
                "code": code,
                "diagnostics": diagnostics,
            }
        ],
    }


async def _send_no_content(send: Send) -> None:
    await send({"type": "http.response.start", "status": 204, "headers": []})
    await send({"type": "http.response.body", "body": b"", "more_body": False})


async def _send_empty_ok(send: Send) -> None:
    await send(
        {
            "type": "http.response.start",
            "status": 200,
            "headers": [(b"content-length", b"0")],
        }
    )
    await send({"type": "http.response.body", "body": b"", "more_body": False})


async def _send_filter_allow(send: Send, *, prefix_mode: bool) -> None:
    if prefix_mode:
        await _send_empty_ok(send)
        return
    await _send_no_content(send)


async def _send_json_bytes(
    send: Send,
    status: int,
    body: bytes,
    *,
    content_type: bytes = _FHIR_JSON_CONTENT_TYPE,
    extra_headers: list[tuple[bytes, bytes]] | None = None,
) -> None:
    headers: list[tuple[bytes, bytes]] = [
        (b"content-type", content_type),
        (b"content-length", str(len(body)).encode("ascii")),
    ]
    if extra_headers:
        headers.extend(extra_headers)
    await send({"type": "http.response.start", "status": status, "headers": headers})
    await send({"type": "http.response.body", "body": body, "more_body": False})


async def _send_head_bytes(
    send: Send,
    status: int,
    content_length: int,
    *,
    content_type: bytes = _JSON_CONTENT_TYPE,
) -> None:
    headers: list[tuple[bytes, bytes]] = [
        (b"content-type", content_type),
        (b"content-length", str(content_length).encode("ascii")),
    ]
    await send({"type": "http.response.start", "status": status, "headers": headers})
    await send({"type": "http.response.body", "body": b"", "more_body": False})


async def _send_operation_outcome(
    send: Send,
    status: int,
    outcome: dict[str, Any],
    *,
    extra_headers: list[tuple[bytes, bytes]] | None = None,
) -> None:
    await _send_json_bytes(
        send,
        status,
        _encode_json_bytes(outcome),
        content_type=_FHIR_JSON_CONTENT_TYPE,
        extra_headers=extra_headers,
    )


async def _send_method_not_allowed(send: Send, method: str, allow: bytes) -> None:
    outcome = _make_error_outcome(
        "not-supported",
        f"HTTP method '{method}' is not allowed for this endpoint",
    )
    await _send_operation_outcome(send, 405, outcome, extra_headers=[(b"allow", allow)])


def _get_header_values(scope: Scope, name: bytes) -> list[str]:
    values: list[str] = []
    for raw_key, raw_val in scope.get("headers", ()):
        if raw_key.lower() == name:
            values.append(raw_val.decode("latin-1"))
    return values


def _parse_content_length(scope: Scope) -> int | None:
    values = _get_header_values(scope, b"content-length")
    if not values:
        return None
    normalized = {val.strip() for val in values}
    if len(normalized) > 1:
        raise _BadRequestError("Conflicting duplicate Content-Length headers")
    raw = next(iter(normalized))
    if not (raw and raw.isascii() and raw.isdigit()):
        raise _BadRequestError(f"Invalid Content-Length header: {raw!r}")
    return int(raw)


def _split_profile_values(raw: str) -> list[str]:
    return [part.strip() for part in raw.split(",") if part.strip()]


def _extract_profile_overrides(scope: Scope) -> list[str]:
    profiles: list[str] = []
    for header_val in _get_header_values(scope, b"x-fhir-profile"):
        profiles.extend(_split_profile_values(header_val))
    raw_query: bytes = scope.get("query_string", b"")
    if raw_query:
        query_str = raw_query.decode("latin-1")
        for key, val in parse_qsl(query_str, keep_blank_values=False):
            if key == "profile":
                profiles.extend(_split_profile_values(val))
    return list(dict.fromkeys(profiles))


async def _read_request_body(scope: Scope, receive: Receive, max_body_bytes: int) -> bytes:
    content_length = _parse_content_length(scope)
    if content_length is not None and content_length > max_body_bytes:
        raise _BodyTooLargeError(
            f"Request body exceeds maximum allowed size of {max_body_bytes} bytes"
        )

    first_msg = await receive()
    if first_msg.get("type") == "http.disconnect":
        raise _ClientDisconnectedError
    first_chunk: bytes = first_msg.get("body", b"")
    if len(first_chunk) > max_body_bytes:
        raise _BodyTooLargeError(
            f"Request body exceeds maximum allowed size of {max_body_bytes} bytes"
        )
    if not first_msg.get("more_body", False):
        return first_chunk

    buf = bytearray(first_chunk)
    while True:
        msg = await receive()
        if msg.get("type") == "http.disconnect":
            raise _ClientDisconnectedError
        chunk: bytes = msg.get("body", b"")
        if len(buf) + len(chunk) > max_body_bytes:
            raise _BodyTooLargeError(
                f"Request body exceeds maximum allowed size of {max_body_bytes} bytes"
            )
        buf.extend(chunk)
        if not msg.get("more_body", False):
            return bytes(buf)


def _parse_json_body(body: bytes) -> Any:
    try:
        text = body.decode("utf-8")
    except UnicodeDecodeError as exc:
        raise _BadRequestError(f"Request body is not valid UTF-8: {exc}") from exc
    if not text.strip():
        raise _BadRequestError("Request body must not be empty")
    try:
        return loads_strict_json(text)
    except (json.JSONDecodeError, ValueError, RecursionError) as exc:
        raise _BadRequestError(f"Invalid JSON payload: {exc}") from exc


def _extract_param_profile(param: dict[str, Any]) -> str | None:
    for key in ("valueUri", "valueCanonical", "valueString"):
        val = param.get(key)
        if isinstance(val, str) and val.strip():
            return val.strip()
    return None


def _scan_parameters_entries(
    raw_params: list[Any],
) -> tuple[bool, Any, list[str], bool]:
    found_resource = False
    target_resource: Any = None
    param_profiles: list[str] = []
    has_validate_param = False

    for entry in raw_params:
        if not isinstance(entry, dict):
            continue
        name = entry.get("name")
        if name == "resource":
            found_resource = True
            target_resource = entry.get("resource")
        elif name == "profile":
            has_validate_param = True
            prof = _extract_param_profile(entry)
            if prof is not None:
                param_profiles.append(prof)
        elif name == "mode":
            has_validate_param = True
    return found_resource, target_resource, param_profiles, has_validate_param


def _unwrap_validate_parameters(
    payload: Any,
    expected_resource_type: str | None,
) -> tuple[Any, list[str]]:
    if not isinstance(payload, dict) or payload.get("resourceType") != "Parameters":
        return payload, []
    raw_params = payload.get("parameter")
    if not isinstance(raw_params, list):
        return payload, []

    found_resource, target_resource, param_profiles, has_validate_param = _scan_parameters_entries(
        raw_params
    )
    if found_resource:
        if not isinstance(target_resource, dict):
            raise _BadRequestError(
                "Parameters 'resource' entry must contain a FHIR resource object"
            )
        return target_resource, param_profiles

    if expected_resource_type == "Parameters":
        return payload, []
    if has_validate_param or expected_resource_type is not None:
        raise _BadRequestError("Parameters wrapper is missing required 'resource' parameter")
    return payload, []


def _match_type_validate_path(path: str) -> str | None:
    if not path.endswith(_VALIDATE_SUFFIX) or path == _VALIDATE_SUFFIX:
        return None
    if path.count("/") != _MIN_TYPE_VALIDATE_SLASHES or not path.startswith("/"):
        return None
    candidate = path[1 : -len(_VALIDATE_SUFFIX)]
    return candidate or None


def _safe_resource_field(payload: Any, key: str) -> str | None:
    if not isinstance(payload, dict):
        return None
    val = payload.get(key)
    return val if isinstance(val, str) and val else None


async def _handle_lifespan(receive: Receive, send: Send) -> None:
    while True:
        message = await receive()
        msg_type = message.get("type")
        if msg_type == "lifespan.startup":
            await send({"type": "lifespan.startup.complete"})
        elif msg_type == "lifespan.shutdown":
            await send({"type": "lifespan.shutdown.complete"})
            return
        else:
            return


class FHIRLanceASGIApp:
    """Zero-framework ASGI 3.0 application exposing FHIRlance validation endpoints."""

    def __init__(self, config: ServerConfig | None = None) -> None:
        """Initialize compiled IG maps, terminology options, and static metadata responses."""
        self.config: ServerConfig = config or ServerConfig()
        self.config.validate()
        self.fhir_version: FhirVersion = resolve_effective_fhir_version(
            self.config.fhir_version, self.config.ig_sources
        )
        self.tx_options: TxOptions = parse_tx_options(
            self.config.tx,
            strict_extensible=self.config.strict_extensible,
            fhir_version=self.fhir_version,
        )
        self._bundle: FhirVersionBundle = get_version_bundle(self.fhir_version)
        self.compiled_profiles: dict[str, CompiledProfile]
        self.compiled_extensions: dict[str, CompiledExtension]
        if self.config.ig_sources:
            self.compiled_profiles, self.compiled_extensions = load_compiled_ig_bundle(
                self.config.ig_sources,
                fhir_version=self.fhir_version,
            )
        else:
            self.compiled_profiles = get_compiled_profiles(self.fhir_version)
            self.compiled_extensions = get_compiled_extensions(self.fhir_version)

        self._healthz_bytes: bytes = _encode_json_bytes(
            {
                "status": "ok",
                "version": _VERSION,
                "fhir_version": self.fhir_version,
                "resources": len(self._bundle.resource_models),
                "profiles": len(self.compiled_profiles),
                "extensions": len(self.compiled_extensions),
                "tx_mode": self.tx_options.mode,
            }
        )
        self._igs_bytes: bytes = _encode_json_bytes(
            {
                "version": _VERSION,
                "fhir_version": self.fhir_version,
                "tx_mode": self.tx_options.mode,
                "strict_extensible": self.config.strict_extensible,
                "best_practice": self.config.best_practice,
                "enforce_must_support": self.config.enforce_must_support,
                "unknown_profile": self.config.unknown_profile,
                "ig_sources": list(self.config.ig_sources),
                "resource_count": len(self._bundle.resource_models),
                "profile_count": len(self.compiled_profiles),
                "extension_count": len(self.compiled_extensions),
                "code_system_count": len(self._bundle.complete_code_systems),
                "value_set_count": len(self._bundle.value_set_specs),
                "profiles": sorted(self.compiled_profiles.keys()),
            }
        )

    def validate_payload(
        self,
        payload: Any,
        *,
        profile_urls: list[str] | None = None,
        expected_resource_type: str | None = None,
    ) -> ValidationOutcome:
        """Validate a parsed FHIR resource or Bundle in a single pass."""
        res_type = _safe_resource_field(payload, "resourceType")
        res_id = _safe_resource_field(payload, "id")
        if (
            expected_resource_type is not None
            and res_type is not None
            and res_type != expected_resource_type
        ):
            return ValidationOutcome(
                issues=[
                    f"Structural[resourceType]: Expected resourceType "
                    f"'{expected_resource_type}' for endpoint "
                    f"'/{expected_resource_type}/$validate', got '{res_type}'"
                ],
                warnings=[],
                resource_type=res_type,
                resource_id=res_id,
            )

        warnings: list[str] = []
        issues = validate_resource(
            payload,
            profile_urls=profile_urls or None,
            ig_sources=self.compiled_profiles,
            fhir_version=self.fhir_version,
            tx=self.tx_options,
            _warnings_out=warnings,
            _compiled_extensions=self.compiled_extensions,
            best_practice=self.config.best_practice,
            enforce_must_support=self.config.enforce_must_support,
            unknown_profile=self.config.unknown_profile,
        )
        return ValidationOutcome(
            issues=issues,
            warnings=warnings,
            resource_type=res_type,
            resource_id=res_id,
        )

    async def _validate_async(
        self,
        payload: Any,
        *,
        profile_urls: list[str] | None = None,
        expected_resource_type: str | None = None,
    ) -> ValidationOutcome:
        if self.tx_options.mode == "remote":
            return await asyncio.to_thread(
                self.validate_payload,
                payload,
                profile_urls=profile_urls,
                expected_resource_type=expected_resource_type,
            )
        return self.validate_payload(
            payload,
            profile_urls=profile_urls,
            expected_resource_type=expected_resource_type,
        )

    async def __call__(self, scope: Scope, receive: Receive, send: Send) -> None:
        """Dispatch ASGI lifespan and HTTP scopes."""
        scope_type = scope.get("type")
        if scope_type == "lifespan":
            await _handle_lifespan(receive, send)
            return
        if scope_type != "http":
            return
        await self._handle_http(scope, receive, send)

    async def _handle_http(self, scope: Scope, receive: Receive, send: Send) -> None:
        path = str(scope.get("path", "/"))
        method = str(scope.get("method", "GET")).upper()

        if path == "/healthz":
            await self._handle_static_json(method, self._healthz_bytes, send)
            return
        if path == "/igs":
            await self._handle_static_json(method, self._igs_bytes, send)
            return
        if path == "/filter" or path.startswith("/filter/"):
            await self._handle_filter(method, scope, receive, send)
            return
        if path == _VALIDATE_SUFFIX:
            await self._handle_validate(method, scope, receive, send, expected_type=None)
            return

        expected_type = _match_type_validate_path(path)
        if expected_type is not None:
            await self._handle_type_validate(method, expected_type, scope, receive, send)
            return

        await _send_operation_outcome(
            send,
            404,
            _make_error_outcome("not-found", f"Route not found: {path}"),
        )

    async def _handle_static_json(self, method: str, payload_bytes: bytes, send: Send) -> None:
        if method == "GET":
            await _send_json_bytes(send, 200, payload_bytes, content_type=_JSON_CONTENT_TYPE)
            return
        if method == "HEAD":
            await _send_head_bytes(send, 200, len(payload_bytes), content_type=_JSON_CONTENT_TYPE)
            return
        await _send_method_not_allowed(send, method, b"GET, HEAD")

    async def _read_and_parse(self, scope: Scope, receive: Receive, send: Send) -> tuple[bool, Any]:
        try:
            body = await _read_request_body(scope, receive, self.config.max_body_bytes)
            return True, _parse_json_body(body)
        except _ClientDisconnectedError:
            return False, None
        except _BodyTooLargeError as exc:
            await _send_operation_outcome(
                send,
                413,
                _make_error_outcome("too-long", str(exc)),
                extra_headers=[(b"connection", b"close")],
            )
            return False, None
        except _BadRequestError as exc:
            await _send_operation_outcome(
                send,
                400,
                _make_error_outcome("invalid", str(exc)),
                extra_headers=[(b"connection", b"close")],
            )
            return False, None

    async def _handle_filter(
        self,
        method: str,
        scope: Scope,
        receive: Receive,
        send: Send,
    ) -> None:
        prefix_mode = str(scope.get("path", "")).startswith("/filter/")
        if method in _FILTER_PASSTHROUGH_METHODS:
            await _send_filter_allow(send, prefix_mode=prefix_mode)
            return
        if method not in _FILTER_VALIDATE_METHODS:
            await _send_method_not_allowed(send, method, b"POST, PUT, GET, HEAD, OPTIONS, DELETE")
            return

        ok, payload = await self._read_and_parse(scope, receive, send)
        if not ok:
            return

        profiles = _extract_profile_overrides(scope)
        result = await self._validate_async(payload, profile_urls=profiles)
        if not result.issues:
            await _send_filter_allow(send, prefix_mode=prefix_mode)
            return

        outcome = issues_to_operation_outcome(
            result.issues,
            resource_type=result.resource_type,
            resource_id=result.resource_id,
            warnings=result.warnings,
        )
        await _send_operation_outcome(send, 422, outcome)

    async def _handle_type_validate(
        self,
        method: str,
        expected_type: str,
        scope: Scope,
        receive: Receive,
        send: Send,
    ) -> None:
        if method != "POST":
            await _send_method_not_allowed(send, method, b"POST")
            return
        if expected_type not in self._bundle.resource_models:
            outcome = _make_error_outcome(
                "not-found",
                f"Unknown FHIR {self.fhir_version.upper()} resourceType: '{expected_type}'",
            )
            await _send_operation_outcome(send, 404, outcome)
            return
        await self._handle_validate(method, scope, receive, send, expected_type=expected_type)

    async def _handle_validate(
        self,
        method: str,
        scope: Scope,
        receive: Receive,
        send: Send,
        *,
        expected_type: str | None,
    ) -> None:
        if method != "POST":
            await _send_method_not_allowed(send, method, b"POST")
            return

        ok, payload = await self._read_and_parse(scope, receive, send)
        if not ok:
            return

        try:
            target, param_profiles = _unwrap_validate_parameters(payload, expected_type)
        except _BadRequestError as exc:
            await _send_operation_outcome(send, 400, _make_error_outcome("invalid", str(exc)))
            return

        profiles = list(dict.fromkeys([*param_profiles, *_extract_profile_overrides(scope)]))
        result = await self._validate_async(
            target,
            profile_urls=profiles,
            expected_resource_type=expected_type,
        )
        outcome = issues_to_operation_outcome(
            result.issues,
            resource_type=result.resource_type,
            resource_id=result.resource_id,
            warnings=result.warnings,
        )
        await _send_operation_outcome(send, 200, outcome)


def create_app(config: ServerConfig | None = None) -> FHIRLanceASGIApp:
    """Create a configured raw ASGI 3.0 FHIRlance validation application."""
    return FHIRLanceASGIApp(config)


def create_app_from_env() -> FHIRLanceASGIApp:
    """ASGI factory entrypoint used by ``uvicorn --workers N`` child processes."""
    raw = os.environ.get(SERVE_CONFIG_ENV)
    config = ServerConfig.from_json(raw) if raw else ServerConfig()
    return create_app(config)


def _import_uvicorn() -> Any:
    try:
        import uvicorn  # noqa: PLC0415
    except ImportError as exc:
        raise RuntimeError(
            "uvicorn is required for 'fhirlance serve'. "
            'Install it with: pip install "fhirlance[serve]"'
        ) from exc
    return uvicorn


def _cleanup_stale_uds(uds_path: str) -> None:
    """Remove an existing stale Unix Domain Socket file before binding."""
    try:
        st = os.lstat(uds_path)
    except FileNotFoundError:
        return
    if stat.S_ISSOCK(st.st_mode):
        os.unlink(uds_path)


def run_server(
    config: ServerConfig | None = None,
    bind: ServeBindOptions | None = None,
) -> None:
    """Validate configuration and launch the FHIRlance ASGI daemon via uvicorn."""
    effective_config = config or ServerConfig()
    effective_bind = bind or ServeBindOptions()
    effective_bind.validate()
    uvicorn_mod = _import_uvicorn()

    if effective_bind.uds is not None:
        _cleanup_stale_uds(effective_bind.uds)
        uvicorn_kwargs: dict[str, Any] = {"uds": effective_bind.uds}
    else:
        uvicorn_kwargs = {"host": effective_bind.host, "port": effective_bind.port}

    if effective_bind.workers > 1:
        # Eagerly validate config and IG sources before spawning workers, without
        # pinning an unused ASGI app instance in the supervisor process.
        effective_config.validate()
        if effective_config.ig_sources:
            load_compiled_ig_bundle(
                effective_config.ig_sources,
                fhir_version=effective_config.fhir_version,
            )
        prev_env = os.environ.get(SERVE_CONFIG_ENV)
        os.environ[SERVE_CONFIG_ENV] = effective_config.to_json()
        try:
            uvicorn_mod.run(
                "fhirlance.server:create_app_from_env",
                factory=True,
                workers=effective_bind.workers,
                **uvicorn_kwargs,
            )
        finally:
            if prev_env is None:
                os.environ.pop(SERVE_CONFIG_ENV, None)
            else:
                os.environ[SERVE_CONFIG_ENV] = prev_env
        return

    app = create_app(effective_config)
    uvicorn_mod.run(app, **uvicorn_kwargs)


__all__ = [
    "DEFAULT_HOST",
    "DEFAULT_MAX_BODY_BYTES",
    "DEFAULT_PORT",
    "DEFAULT_WORKERS",
    "SERVE_CONFIG_ENV",
    "FHIRLanceASGIApp",
    "ServeBindOptions",
    "ServerConfig",
    "ValidationOutcome",
    "create_app",
    "create_app_from_env",
    "run_server",
]
