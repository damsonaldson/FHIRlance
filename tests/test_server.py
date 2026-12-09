"""Unit and integration tests for fhirlance.server and `fhirlance serve`."""

from __future__ import annotations

import asyncio
import builtins
import http.client
import json
import os
import socket
import stat
import sys
import tempfile
import threading
import time
from pathlib import Path
from typing import Any
from unittest.mock import MagicMock, patch

import pytest
import uvicorn

from fhirlance import cli
from fhirlance.resource_validator import validate_resource
from fhirlance.server import (
    DEFAULT_HOST,
    DEFAULT_MAX_BODY_BYTES,
    DEFAULT_PORT,
    DEFAULT_WORKERS,
    SERVE_CONFIG_ENV,
    FHIRLanceASGIApp,
    ServeBindOptions,
    ServerConfig,
    _cleanup_stale_uds,
    create_app,
    create_app_from_env,
    run_server,
)

US_CORE_PATIENT_URL = "http://hl7.org/fhir/us/core/StructureDefinition/us-core-patient"


def _valid_patient(*, pid: str = "p1") -> dict[str, Any]:
    return {
        "resourceType": "Patient",
        "id": pid,
        "active": True,
        "name": [{"family": "Smith", "given": ["Jane"]}],
        "gender": "female",
    }


def _invalid_patient() -> dict[str, Any]:
    return {
        "resourceType": "Patient",
        "id": "bad-1",
        "gender": "not-a-valid-gender",
        "unknownField": 123,
    }


def _valid_transaction_bundle() -> dict[str, Any]:
    return {
        "resourceType": "Bundle",
        "id": "tx-1",
        "type": "transaction",
        "entry": [
            {
                "fullUrl": "urn:uuid:11111111-1111-1111-1111-111111111111",
                "resource": _valid_patient(pid="pat-tx"),
                "request": {"method": "POST", "url": "Patient"},
            },
            {
                "fullUrl": "urn:uuid:22222222-2222-2222-2222-222222222222",
                "resource": {
                    "resourceType": "Observation",
                    "id": "obs-tx",
                    "status": "final",
                    "code": {
                        "coding": [
                            {
                                "system": "http://loinc.org",
                                "code": "29463-7",
                                "display": "Body Weight",
                            }
                        ]
                    },
                    "subject": {"reference": "urn:uuid:11111111-1111-1111-1111-111111111111"},
                    "contained": [
                        {
                            "resourceType": "Practitioner",
                            "id": "prac-1",
                            "active": True,
                        }
                    ],
                    "performer": [{"reference": "#prac-1"}],
                },
                "request": {"method": "POST", "url": "Observation"},
            },
        ],
    }


def _asgi_request(
    app: FHIRLanceASGIApp,
    method: str,
    path: str,
    *,
    body: bytes | list[bytes] = b"",
    headers: list[tuple[bytes, bytes]] | None = None,
) -> tuple[int, dict[str, str], bytes]:
    """Invoke an ASGI app directly in-memory and return (status, headers, body)."""
    raw_path, _, raw_query = path.partition("?")
    chunks = body if isinstance(body, list) else [body]
    messages: list[dict[str, Any]] = [
        {
            "type": "http.request",
            "body": chunk,
            "more_body": idx < len(chunks) - 1,
        }
        for idx, chunk in enumerate(chunks)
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


def _assert_valid_operation_outcome(body: bytes) -> dict[str, Any]:
    data: dict[str, Any] = json.loads(body.decode("utf-8"))
    assert data["resourceType"] == "OperationOutcome"
    assert validate_resource(data) == []
    return data


# ---------------------------------------------------------------------------
# Lifespan & non-HTTP scopes
# ---------------------------------------------------------------------------


def test_asgi_lifespan_and_non_http_scopes() -> None:
    app = create_app()
    events = iter([{"type": "lifespan.startup"}, {"type": "lifespan.shutdown"}])
    sent: list[dict[str, Any]] = []

    async def receive() -> dict[str, Any]:
        return next(events)

    async def send(message: dict[str, Any]) -> None:
        sent.append(message)

    asyncio.run(app({"type": "lifespan"}, receive, send))
    assert sent == [
        {"type": "lifespan.startup.complete"},
        {"type": "lifespan.shutdown.complete"},
    ]

    # Unexpected lifespan event exits cleanly
    sent.clear()
    weird = iter([{"type": "lifespan.unknown"}])

    async def receive_weird() -> dict[str, Any]:
        return next(weird)

    asyncio.run(app({"type": "lifespan"}, receive_weird, send))
    assert sent == []

    # Non-HTTP scope (e.g. websocket) is ignored cleanly
    asyncio.run(app({"type": "websocket"}, receive_weird, send))
    assert sent == []


# ---------------------------------------------------------------------------
# /healthz and /igs
# ---------------------------------------------------------------------------


def test_healthz_and_igs_endpoints() -> None:
    app = create_app()

    status, headers, body = _asgi_request(app, "GET", "/healthz")
    assert status == 200
    assert headers["content-type"] == "application/json; charset=utf-8"
    health = json.loads(body)
    assert health["status"] == "ok"
    assert health["resources"] == 146
    assert health["profiles"] >= 198
    assert health["extensions"] >= 441
    assert health["tx_mode"] == "local"

    head_status, head_headers, head_body = _asgi_request(app, "HEAD", "/healthz")
    assert head_status == 200
    assert head_body == b""
    assert int(head_headers["content-length"]) == len(body)

    post_status, post_headers, post_body = _asgi_request(app, "POST", "/healthz")
    assert post_status == 405
    assert "GET" in post_headers["allow"]
    _assert_valid_operation_outcome(post_body)

    igs_status, igs_headers, igs_body = _asgi_request(app, "GET", "/igs")
    assert igs_status == 200
    assert igs_headers["content-type"] == "application/json; charset=utf-8"
    igs_data = json.loads(igs_body)
    assert igs_data["resource_count"] == 146
    assert igs_data["profile_count"] == len(igs_data["profiles"])
    assert igs_data["code_system_count"] >= 3000
    assert igs_data["value_set_count"] >= 7000
    assert US_CORE_PATIENT_URL in igs_data["profiles"]

    igs_head_status, igs_head_headers, igs_head_body = _asgi_request(app, "HEAD", "/igs")
    assert igs_head_status == 200
    assert igs_head_body == b""
    assert int(igs_head_headers["content-length"]) == len(igs_body)


# ---------------------------------------------------------------------------
# /filter and Envoy ext_authz prefix mode
# ---------------------------------------------------------------------------


def test_filter_valid_and_invalid_resources() -> None:
    app = create_app()
    valid_bytes = json.dumps(_valid_patient()).encode("utf-8")
    invalid_bytes = json.dumps(_invalid_patient()).encode("utf-8")

    # POST /filter valid -> 204 No Content with empty body
    status, headers, body = _asgi_request(app, "POST", "/filter", body=valid_bytes)
    assert status == 204
    assert body == b""
    assert "content-type" not in headers
    assert "content-length" not in headers

    # Envoy prefix mode: POST /filter/fhir/R4/Patient and PUT /filter/Patient/p1 -> 200 OK
    for method, path in (
        ("POST", "/filter/"),
        ("POST", "/filter/fhir/R4/Patient"),
        ("PUT", "/filter/Patient/p1"),
    ):
        st, h, b = _asgi_request(app, method, path, body=valid_bytes)
        assert st == 200
        assert h["content-length"] == "0"
        assert b == b""

    # Invalid resource -> 422 Unprocessable Entity + OperationOutcome
    st422, h422, b422 = _asgi_request(app, "POST", "/filter/fhir/R4/Patient", body=invalid_bytes)
    assert st422 == 422
    assert h422["content-type"] == "application/fhir+json; charset=utf-8"
    oo = _assert_valid_operation_outcome(b422)
    assert any(issue["severity"] == "error" for issue in oo["issue"])


@pytest.mark.parametrize("method", ["GET", "HEAD", "OPTIONS", "DELETE"])
@pytest.mark.parametrize(
    ("path", "expected_status"),
    [
        ("/filter", 204),
        ("/filter/", 200),
        ("/filter/fhir/R4/Patient/123", 200),
    ],
)
def test_filter_passthrough_methods(method: str, path: str, expected_status: int) -> None:
    app = create_app()
    status, headers, body = _asgi_request(app, method, path)
    assert status == expected_status
    assert body == b""
    assert headers["x-fhirlance-version"] == "1.0.0"
    assert headers["x-fhirlance-ig-digest"] == app.ig_digest
    assert headers["x-fhirlance-tx-mode"] == "local"
    assert "x-request-id" in headers
    assert "traceparent" in headers
    if expected_status == 204:
        assert "content-length" not in headers
    else:
        assert headers["content-length"] == "0"


def test_filter_method_not_allowed_and_warnings_only() -> None:
    app = create_app(ServerConfig(best_practice=True))

    # PATCH on /filter -> 405
    status, headers, body = _asgi_request(app, "PATCH", "/filter/Patient/1")
    assert status == 405
    assert "POST" in headers["allow"]
    _assert_valid_operation_outcome(body)

    # Patient without text.div triggers best-practice warning only -> 204 on /filter
    valid_bytes = json.dumps(_valid_patient()).encode("utf-8")
    st204, _, b204 = _asgi_request(app, "POST", "/filter", body=valid_bytes)
    assert st204 == 204
    assert b204 == b""

    # Invalid resource with best_practice -> 422 contains both errors and warnings
    invalid_bytes = json.dumps(_invalid_patient()).encode("utf-8")
    st422, _, b422 = _asgi_request(app, "POST", "/filter", body=invalid_bytes)
    assert st422 == 422
    oo = _assert_valid_operation_outcome(b422)
    severities = {issue["severity"] for issue in oo["issue"]}
    assert "error" in severities
    assert "warning" in severities


# ---------------------------------------------------------------------------
# /$validate and /{resourceType}/$validate (raw + Parameters wrapper)
# ---------------------------------------------------------------------------


def test_validate_endpoints_raw_resources() -> None:
    app = create_app()
    valid_bytes = json.dumps(_valid_patient()).encode("utf-8")
    invalid_bytes = json.dumps(_invalid_patient()).encode("utf-8")

    # POST /$validate valid -> 200 OK informational OperationOutcome
    st, headers, body = _asgi_request(app, "POST", "/$validate", body=valid_bytes)
    assert st == 200
    assert headers["content-type"] == "application/fhir+json; charset=utf-8"
    oo = _assert_valid_operation_outcome(body)
    assert oo["issue"][0]["severity"] == "information"
    assert oo["issue"][0]["code"] == "informational"

    # POST /$validate invalid -> 200 OK with error issues
    st, _, body = _asgi_request(app, "POST", "/$validate", body=invalid_bytes)
    assert st == 200
    oo = _assert_valid_operation_outcome(body)
    assert any(i["severity"] == "error" for i in oo["issue"])

    # POST /Patient/$validate valid -> 200 OK informational
    st, _, body = _asgi_request(app, "POST", "/Patient/$validate", body=valid_bytes)
    assert st == 200
    oo = _assert_valid_operation_outcome(body)
    assert oo["issue"][0]["severity"] == "information"

    # POST /Observation/$validate with Patient -> 200 OK with mismatch error
    st, _, body = _asgi_request(app, "POST", "/Observation/$validate", body=valid_bytes)
    assert st == 200
    oo = _assert_valid_operation_outcome(body)
    assert oo["issue"][0]["severity"] == "error"
    assert "Observation" in oo["issue"][0]["diagnostics"]
    assert "Patient" in oo["issue"][0]["diagnostics"]

    # Unknown resourceType endpoint -> 404 Not Found
    st, _, body = _asgi_request(app, "POST", "/NotAResource/$validate", body=valid_bytes)
    assert st == 404
    oo = _assert_valid_operation_outcome(body)
    assert oo["issue"][0]["code"] == "not-found"

    # Method not allowed on /$validate and /Patient/$validate
    for path in ("/$validate", "/Patient/$validate"):
        st, headers, body = _asgi_request(app, "GET", path)
        assert st == 405
        assert headers["allow"] == "POST"
        _assert_valid_operation_outcome(body)

    # Non-matching routes -> 404
    for path in ("/unknown", "/a/b/$validate", "//$validate", "/filter2"):
        st, _, body = _asgi_request(app, "POST", path, body=valid_bytes)
        assert st == 404
        _assert_valid_operation_outcome(body)


def test_validate_parameters_wrapper_and_edge_cases() -> None:
    app = create_app()

    # Standard Parameters wrapper with resource + profile (valueUri)
    params_payload = {
        "resourceType": "Parameters",
        "parameter": [
            {"name": "mode", "valueCode": "create"},
            {"name": "resource", "resource": _valid_patient()},
            {"name": "profile", "valueUri": US_CORE_PATIENT_URL},
            "ignored-non-dict",
        ],
    }
    st, _, body = _asgi_request(
        app, "POST", "/$validate", body=json.dumps(params_payload).encode("utf-8")
    )
    assert st == 200
    oo = _assert_valid_operation_outcome(body)
    # Minimal patient is missing US Core required identifier -> error from profile!
    assert any(US_CORE_PATIENT_URL in i["diagnostics"] for i in oo["issue"])

    # Parameters wrapper with valueCanonical on /Patient/$validate
    params_canonical = {
        "resourceType": "Parameters",
        "parameter": [
            {"name": "resource", "resource": _valid_patient()},
            {"name": "profile", "valueCanonical": US_CORE_PATIENT_URL},
        ],
    }
    st, _, body = _asgi_request(
        app, "POST", "/Patient/$validate", body=json.dumps(params_canonical).encode("utf-8")
    )
    assert st == 200
    oo = _assert_valid_operation_outcome(body)
    assert any(US_CORE_PATIENT_URL in i["diagnostics"] for i in oo["issue"])

    # Parameters wrapper with blank profile value ignored cleanly
    params_blank_prof = {
        "resourceType": "Parameters",
        "parameter": [
            {"name": "resource", "resource": _valid_patient()},
            {"name": "profile", "valueString": "   "},
        ],
    }
    st, _, body = _asgi_request(
        app, "POST", "/$validate", body=json.dumps(params_blank_prof).encode("utf-8")
    )
    assert st == 200
    oo = _assert_valid_operation_outcome(body)
    assert oo["issue"][0]["severity"] == "information"


def test_validate_parameters_wrapper_errors_and_raw_parameters() -> None:
    app = create_app()

    # Parameters wrapper with invalid non-dict resource entry -> 400
    bad_params_res = {
        "resourceType": "Parameters",
        "parameter": [{"name": "resource", "valueString": "not-a-resource"}],
    }
    st, _, body = _asgi_request(
        app, "POST", "/$validate", body=json.dumps(bad_params_res).encode("utf-8")
    )
    assert st == 400
    _assert_valid_operation_outcome(body)

    # Parameters wrapper missing resource when profile param present -> 400
    missing_res = {
        "resourceType": "Parameters",
        "parameter": [{"name": "profile", "valueUri": US_CORE_PATIENT_URL}],
    }
    st, _, body = _asgi_request(
        app, "POST", "/$validate", body=json.dumps(missing_res).encode("utf-8")
    )
    assert st == 400
    _assert_valid_operation_outcome(body)

    # Parameters wrapper missing resource on /Patient/$validate -> 400
    raw_params = {
        "resourceType": "Parameters",
        "parameter": [{"name": "foo", "valueString": "bar"}],
    }
    st, _, body = _asgi_request(
        app, "POST", "/Patient/$validate", body=json.dumps(raw_params).encode("utf-8")
    )
    assert st == 400
    _assert_valid_operation_outcome(body)

    # Raw Parameters resource on /Parameters/$validate and /$validate -> validated directly!
    for path in ("/Parameters/$validate", "/$validate"):
        st, _, body = _asgi_request(app, "POST", path, body=json.dumps(raw_params).encode("utf-8"))
        assert st == 200
        oo = _assert_valid_operation_outcome(body)
        assert oo["issue"][0]["severity"] == "information"

    # Parameters with non-list parameter field -> falls through to structural validation
    bad_struct_params = {"resourceType": "Parameters", "parameter": "not-a-list"}
    st, _, body = _asgi_request(
        app, "POST", "/$validate", body=json.dumps(bad_struct_params).encode("utf-8")
    )
    assert st == 200
    oo = _assert_valid_operation_outcome(body)
    assert any(i["severity"] == "error" for i in oo["issue"])


# ---------------------------------------------------------------------------
# Profile overrides (X-FHIR-Profile & ?profile=), custom -ig, and Bundles
# ---------------------------------------------------------------------------


def test_profile_header_and_query_overrides() -> None:
    app = create_app()
    valid_bytes = json.dumps(_valid_patient()).encode("utf-8")

    # X-FHIR-Profile header triggers US Core Patient validation -> 422 on /filter
    st, _, body = _asgi_request(
        app,
        "POST",
        "/filter",
        body=valid_bytes,
        headers=[(b"X-FHIR-Profile", US_CORE_PATIENT_URL.encode("ascii"))],
    )
    assert st == 422
    oo = _assert_valid_operation_outcome(body)
    assert any(US_CORE_PATIENT_URL in i["diagnostics"] for i in oo["issue"])

    # ?profile= query parameter (including comma-separated & duplicate)
    query_path = f"/$validate?other=1&profile={US_CORE_PATIENT_URL},{US_CORE_PATIENT_URL}"
    st, _, body = _asgi_request(app, "POST", query_path, body=valid_bytes)
    assert st == 200
    oo = _assert_valid_operation_outcome(body)
    assert any(US_CORE_PATIENT_URL in i["diagnostics"] for i in oo["issue"])


def test_custom_ig_and_validation_flags(tmp_path: Path) -> None:
    sd_url = "http://example.org/fhir/StructureDefinition/custom-patient-serve"
    sd_file = tmp_path / "sd-custom-patient.json"
    sd_file.write_text(
        json.dumps(
            {
                "resourceType": "StructureDefinition",
                "id": "custom-patient-serve",
                "url": sd_url,
                "name": "CustomPatientServe",
                "status": "active",
                "kind": "resource",
                "abstract": False,
                "type": "Patient",
                "baseDefinition": "http://hl7.org/fhir/StructureDefinition/Patient",
                "derivation": "constraint",
                "differential": {
                    "element": [
                        {"id": "Patient", "path": "Patient"},
                        {"id": "Patient.birthDate", "path": "Patient.birthDate", "min": 1},
                    ]
                },
            }
        ),
        encoding="utf-8",
    )

    app = create_app(
        ServerConfig(
            ig_sources=(str(sd_file),),
            unknown_profile="error",
            tx="off",
        )
    )

    # /igs includes the custom IG source and profile URL
    st, _, body = _asgi_request(app, "GET", "/igs")
    assert st == 200
    igs_data = json.loads(body)
    assert str(sd_file) in igs_data["ig_sources"]
    assert sd_url in igs_data["profiles"]
    assert igs_data["tx_mode"] == "off"

    # Patient missing birthDate fails custom profile
    patient = _valid_patient()
    st, _, body = _asgi_request(
        app,
        "POST",
        "/filter",
        body=json.dumps(patient).encode("utf-8"),
        headers=[(b"x-fhir-profile", sd_url.encode("ascii"))],
    )
    assert st == 422
    oo = _assert_valid_operation_outcome(body)
    assert any("birthDate" in i["diagnostics"] for i in oo["issue"])

    # Adding birthDate passes custom profile -> 204
    patient["birthDate"] = "1990-01-01"
    st, _, _ = _asgi_request(
        app,
        "POST",
        "/filter",
        body=json.dumps(patient).encode("utf-8"),
        headers=[(b"x-fhir-profile", sd_url.encode("ascii"))],
    )
    assert st == 204

    # Unknown profile fails when unknown_profile="error"
    st, _, body = _asgi_request(
        app,
        "POST",
        "/filter",
        body=json.dumps(patient).encode("utf-8"),
        headers=[(b"x-fhir-profile", b"http://example.org/StructureDefinition/does-not-exist")],
    )
    assert st == 422
    _assert_valid_operation_outcome(body)


def test_single_pass_bundle_validation() -> None:
    app = create_app()
    bundle = _valid_transaction_bundle()

    # Valid transaction bundle with urn:uuid + #contained refs -> 204 / 200 OK
    st, _, b = _asgi_request(app, "POST", "/filter", body=json.dumps(bundle).encode("utf-8"))
    assert st == 204
    assert b == b""

    st, _, body = _asgi_request(app, "POST", "/$validate", body=json.dumps(bundle).encode("utf-8"))
    assert st == 200
    oo = _assert_valid_operation_outcome(body)
    assert oo["issue"][0]["severity"] == "information"

    # Outer Bundle invariant violation (bdl-3: collection bundle entry must not have request)
    bad_outer = _valid_transaction_bundle()
    bad_outer["type"] = "collection"
    st, _, body = _asgi_request(app, "POST", "/filter", body=json.dumps(bad_outer).encode("utf-8"))
    assert st == 422
    oo = _assert_valid_operation_outcome(body)
    assert any("bdl-3" in i["diagnostics"] for i in oo["issue"])

    # Inner entry resource error (invalid status on Observation) caught in single pass
    bad_inner = _valid_transaction_bundle()
    bad_inner["entry"][1]["resource"]["status"] = "bogus-status"
    st, _, body = _asgi_request(app, "POST", "/filter", body=json.dumps(bad_inner).encode("utf-8"))
    assert st == 422
    oo = _assert_valid_operation_outcome(body)
    assert any("entry[1].resource" in i["diagnostics"] for i in oo["issue"])


# ---------------------------------------------------------------------------
# Body size limits (413), chunked streaming, invalid JSON (400), disconnects
# ---------------------------------------------------------------------------


def test_body_size_limits_and_chunked_streaming() -> None:
    app = create_app(ServerConfig(max_body_bytes=128))
    valid_bytes = json.dumps(_valid_patient()).encode("utf-8")
    assert len(valid_bytes) <= 128

    # Valid multi-chunk (3 chunks) request succeeds
    third = len(valid_bytes) // 3
    st, _, _ = _asgi_request(
        app,
        "POST",
        "/filter",
        body=[valid_bytes[:third], valid_bytes[third : 2 * third], valid_bytes[2 * third :]],
    )
    assert st == 204

    # Oversized Content-Length header rejected immediately with 413 + Connection: close
    st, headers, body = _asgi_request(
        app,
        "POST",
        "/filter",
        body=valid_bytes,
        headers=[(b"content-length", b"9999")],
    )
    assert st == 413
    assert headers.get("connection") == "close"
    oo = _assert_valid_operation_outcome(body)
    assert oo["issue"][0]["code"] == "too-long"

    # Oversized single chunk without Content-Length -> 413
    st, _, body = _asgi_request(app, "POST", "/$validate", body=b"{" + b" " * 200 + b"}")
    assert st == 413
    oo = _assert_valid_operation_outcome(body)
    assert oo["issue"][0]["code"] == "too-long"

    # Oversized multi-chunk stream without Content-Length -> 413
    st, _, body = _asgi_request(app, "POST", "/filter", body=[b" " * 80, b" " * 80])
    assert st == 413
    oo = _assert_valid_operation_outcome(body)
    assert oo["issue"][0]["code"] == "too-long"

    # Invalid / quirky / conflicting duplicate Content-Length headers -> 400 + Connection: close
    for bad_cl in (b"not-a-number", b"-5", b"1_000", b"+5", b""):
        st, headers, body = _asgi_request(
            app, "POST", "/filter", body=valid_bytes, headers=[(b"content-length", bad_cl)]
        )
        assert st == 400
        assert headers.get("connection") == "close"
        _assert_valid_operation_outcome(body)

    st, headers, body = _asgi_request(
        app,
        "POST",
        "/filter",
        body=valid_bytes,
        headers=[(b"content-length", b"10"), (b"content-length", b"20")],
    )
    assert st == 400
    assert headers.get("connection") == "close"
    _assert_valid_operation_outcome(body)


def test_invalid_json_utf8_empty_and_non_dict_bodies() -> None:
    app = create_app()

    for bad_body in (b"", b"   \n\t ", b"\xff\xfe", b"{not valid json", b'{"a": NaN}'):
        for path in ("/filter", "/$validate"):
            st, _, body = _asgi_request(app, "POST", path, body=bad_body)
            assert st == 400
            oo = _assert_valid_operation_outcome(body)
            assert oo["issue"][0]["code"] == "invalid"

    # Deeply nested JSON triggers RecursionError -> 400 OperationOutcome (not 500)
    deeply_nested = b"[" * 50_000 + b"]" * 50_000
    st_rec, _, body_rec = _asgi_request(app, "POST", "/filter", body=deeply_nested)
    assert st_rec == 400
    oo_rec = _assert_valid_operation_outcome(body_rec)
    assert oo_rec["issue"][0]["code"] == "invalid"

    # Valid JSON array (non-object) -> 422 on /filter, 200 structural error on /$validate
    st_f, _, body_f = _asgi_request(app, "POST", "/filter", body=b"[1, 2, 3]")
    assert st_f == 422
    _assert_valid_operation_outcome(body_f)

    st_v, _, body_v = _asgi_request(app, "POST", "/$validate", body=b"[1, 2, 3]")
    assert st_v == 200
    oo_v = _assert_valid_operation_outcome(body_v)
    assert oo_v["issue"][0]["code"] == "structure"


def test_client_disconnect_during_body_read() -> None:
    app = create_app()
    sent: list[dict[str, Any]] = []

    async def send(msg: dict[str, Any]) -> None:
        sent.append(msg)

    scope: dict[str, Any] = {
        "type": "http",
        "method": "POST",
        "path": "/filter",
        "headers": [],
        "query_string": b"",
    }

    # Immediate disconnect on first receive
    async def recv_immediate() -> dict[str, Any]:
        return {"type": "http.disconnect"}

    asyncio.run(app(scope, recv_immediate, send))
    assert sent == []

    # Disconnect mid-stream after first chunk
    mid_msgs: list[dict[str, Any]] = [
        {"type": "http.request", "body": b'{"resourceType":', "more_body": True},
        {"type": "http.disconnect"},
    ]
    msgs = iter(mid_msgs)

    async def recv_midstream() -> dict[str, Any]:
        return next(msgs)

    asyncio.run(app(scope, recv_midstream, send))
    assert sent == []


# ---------------------------------------------------------------------------
# ServerConfig, ServeBindOptions, create_app_from_env, run_server, CLI
# ---------------------------------------------------------------------------


def test_server_config_and_bind_options_validation() -> None:
    cfg = ServerConfig(
        ig_sources=("ig1.tgz",),
        tx="off",
        strict_extensible=True,
        best_practice=True,
        enforce_must_support=True,
        unknown_profile="warning",
        max_body_bytes=4096,
    )
    roundtrip = ServerConfig.from_json(cfg.to_json())
    assert roundtrip == cfg
    assert roundtrip.validate().mode == "off"

    with pytest.raises(ValueError, match="max-body-bytes"):
        ServerConfig(max_body_bytes=0).validate()
    with pytest.raises(ValueError, match="unknown_profile"):
        ServerConfig(unknown_profile="bogus").validate()

    with pytest.raises(TypeError, match="object"):
        ServerConfig.from_json("[]")
    with pytest.raises(TypeError, match="ig_sources"):
        ServerConfig.from_json('{"ig_sources": "not-a-list"}')
    with pytest.raises(TypeError, match="max_body_bytes"):
        ServerConfig.from_json('{"max_body_bytes": true}')
    with pytest.raises(TypeError, match="tx"):
        ServerConfig.from_json('{"tx": null}')
    with pytest.raises(TypeError, match="best_practice"):
        ServerConfig.from_json('{"best_practice": "false"}')

    ServeBindOptions(host="127.0.0.1", port=8080, workers=1).validate()
    ServeBindOptions(uds="/tmp/fhirlance.sock", workers=2).validate()
    with pytest.raises(ValueError, match="workers"):
        ServeBindOptions(workers=0).validate()
    with pytest.raises(ValueError, match="port"):
        ServeBindOptions(port=70000).validate()
    with pytest.raises(ValueError, match="uds"):
        ServeBindOptions(uds="   ").validate()


def test_remote_tx_mode_offloads_to_thread() -> None:
    app = create_app(ServerConfig(tx="https://tx.example.org/r4"))
    patient = {"resourceType": "Patient", "id": "remote-1", "active": True}
    st, _, body = _asgi_request(app, "POST", "/$validate", body=json.dumps(patient).encode("utf-8"))
    assert st == 200
    oo = _assert_valid_operation_outcome(body)
    assert oo["issue"][0]["severity"] == "information"


def test_create_app_from_env(monkeypatch: pytest.MonkeyPatch) -> None:
    monkeypatch.delenv(SERVE_CONFIG_ENV, raising=False)
    default_app = create_app_from_env()
    assert default_app.config == ServerConfig()

    custom = ServerConfig(tx="off", best_practice=True, max_body_bytes=2048)
    monkeypatch.setenv(SERVE_CONFIG_ENV, custom.to_json())
    env_app = create_app_from_env()
    assert env_app.config == custom


def test_run_server_missing_uvicorn_raises_clear_error(monkeypatch: pytest.MonkeyPatch) -> None:
    real_import = builtins.__import__

    def fake_import(name: str, *args: Any, **kwargs: Any) -> Any:
        if name == "uvicorn":
            raise ImportError("No module named 'uvicorn'")
        return real_import(name, *args, **kwargs)

    monkeypatch.setattr(builtins, "__import__", fake_import)
    with pytest.raises(RuntimeError, match=r'pip install "fhirlance\[serve\]"'):
        run_server()


def test_run_server_single_and_multi_worker_invocations(
    monkeypatch: pytest.MonkeyPatch,
) -> None:
    fake_uvicorn = MagicMock()
    with patch("fhirlance.server._import_uvicorn", return_value=fake_uvicorn):
        # Single worker TCP
        run_server(ServerConfig(tx="off"), ServeBindOptions(host="127.0.0.2", port=9090, workers=1))
        args, kwargs = fake_uvicorn.run.call_args
        assert isinstance(args[0], FHIRLanceASGIApp)
        assert kwargs == {"host": "127.0.0.2", "port": 9090, "access_log": False}

        # Single worker UDS
        fake_uvicorn.reset_mock()
        run_server(ServerConfig(), ServeBindOptions(uds="/tmp/test.sock", workers=1))
        args, kwargs = fake_uvicorn.run.call_args
        assert isinstance(args[0], FHIRLanceASGIApp)
        assert kwargs == {"uds": "/tmp/test.sock", "access_log": False}

        # Multi-worker sets and cleans up SERVE_CONFIG_ENV
        monkeypatch.delenv(SERVE_CONFIG_ENV, raising=False)
        observed_env: list[str | None] = []

        def capture_env(*_a: Any, **_kw: Any) -> None:
            observed_env.append(os.environ.get(SERVE_CONFIG_ENV))

        fake_uvicorn.run.side_effect = capture_env
        cfg = ServerConfig(best_practice=True, max_body_bytes=1024)
        run_server(cfg, ServeBindOptions(host="127.0.0.1", port=8081, workers=2))
        args, kwargs = fake_uvicorn.run.call_args
        assert args == ("fhirlance.server:create_app_from_env",)
        assert kwargs == {
            "factory": True,
            "workers": 2,
            "host": "127.0.0.1",
            "port": 8081,
            "access_log": False,
        }
        assert observed_env[0] == cfg.to_json()
        assert SERVE_CONFIG_ENV not in os.environ

        # Multi-worker restores pre-existing SERVE_CONFIG_ENV (and validates IG sources eagerly)
        monkeypatch.setenv(SERVE_CONFIG_ENV, "previous-value")
        run_server(cfg, ServeBindOptions(uds="/tmp/w2.sock", workers=2))
        assert os.environ.get(SERVE_CONFIG_ENV) == "previous-value"

        with pytest.raises(FileNotFoundError, match="IG source not found"):
            run_server(
                ServerConfig(ig_sources=("missing-multi-worker-ig.tgz",)),
                ServeBindOptions(host="127.0.0.1", port=8082, workers=2),
            )


def test_cli_serve_flags_and_error_codes(capsys: pytest.CaptureFixture[str]) -> None:
    captured: list[tuple[ServerConfig, ServeBindOptions]] = []

    def fake_run_server(config: ServerConfig, bind: ServeBindOptions) -> None:
        captured.append((config, bind))

    with patch.object(cli, "run_server", side_effect=fake_run_server):
        rc = cli.main(["serve"])
        assert rc == 0
        cfg, bind = captured[-1]
        assert bind == ServeBindOptions(
            host=DEFAULT_HOST,
            port=DEFAULT_PORT,
            uds=None,
            workers=DEFAULT_WORKERS,
        )
        assert cfg == ServerConfig(max_body_bytes=DEFAULT_MAX_BODY_BYTES)

        rc = cli.main(
            [
                "serve",
                "--uds",
                "/tmp/fhirlance.sock",
                "--workers",
                "4",
                "--max-body-bytes",
                "1048576",
                "-ig",
                "custom.tgz",
                "--tx",
                "off",
                "--strict-extensible",
                "--best-practice",
                "--enforce-must-support",
                "--unknown-profile",
                "warning",
            ]
        )
        assert rc == 0
        cfg, bind = captured[-1]
        assert bind.uds == "/tmp/fhirlance.sock"
        assert bind.workers == 4
        assert cfg.max_body_bytes == 1048576
        assert cfg.ig_sources == ("custom.tgz",)
        assert cfg.tx == "off"
        assert cfg.strict_extensible is True
        assert cfg.best_practice is True
        assert cfg.enforce_must_support is True
        assert cfg.unknown_profile == "warning"

    # Missing IG file -> exit code 2
    rc = cli.main(["serve", "-ig", "nonexistent-ig-package.tgz"])
    assert rc == 2
    assert "Error:" in capsys.readouterr().err

    # Invalid --workers -> exit code 2
    rc = cli.main(["serve", "--workers", "0"])
    assert rc == 2
    assert "Error:" in capsys.readouterr().err

    # Missing uvicorn RuntimeError -> exit code 1
    with patch.object(cli, "run_server", side_effect=RuntimeError("uvicorn missing")):
        rc = cli.main(["serve"])
        assert rc == 1
        assert "uvicorn missing" in capsys.readouterr().err

    # Socket bind OSError -> exit code 1
    with patch.object(cli, "run_server", side_effect=OSError("address in use")):
        rc = cli.main(["serve"])
        assert rc == 1
        assert "address in use" in capsys.readouterr().err


# ---------------------------------------------------------------------------
# Live uvicorn end-to-end tests (TCP + POSIX Unix Domain Socket)
# ---------------------------------------------------------------------------


def _free_tcp_port() -> int:
    with socket.socket(socket.AF_INET, socket.SOCK_STREAM) as sock:
        sock.bind(("127.0.0.1", 0))
        return int(sock.getsockname()[1])


def _wait_for_server(server: uvicorn.Server, timeout: float = 5.0) -> None:
    deadline = time.monotonic() + timeout
    while not server.started and time.monotonic() < deadline:
        time.sleep(0.02)
    assert server.started, "uvicorn server failed to start in time"


def _http_call(
    conn: http.client.HTTPConnection,
    method: str,
    path: str,
    body: bytes = b"",
    headers: dict[str, str] | None = None,
) -> tuple[int, bytes]:
    conn.request(method, path, body=body, headers=headers or {})
    resp = conn.getresponse()
    return resp.status, resp.read()


def test_live_uvicorn_tcp_end_to_end() -> None:
    port = _free_tcp_port()
    app = create_app(ServerConfig(max_body_bytes=4096))
    uv_config = uvicorn.Config(
        app,
        host="127.0.0.1",
        port=port,
        log_level="error",
        access_log=False,
    )
    server = uvicorn.Server(uv_config)
    thread = threading.Thread(target=server.run, daemon=True)
    thread.start()
    try:
        _wait_for_server(server)
        conn = http.client.HTTPConnection("127.0.0.1", port, timeout=5)
        try:
            st, body = _http_call(conn, "GET", "/healthz")
            assert st == 200
            assert json.loads(body)["status"] == "ok"

            valid_bytes = json.dumps(_valid_patient()).encode("utf-8")
            assert _http_call(conn, "POST", "/filter", valid_bytes) == (204, b"")
            assert _http_call(conn, "GET", "/filter/fhir/R4/Patient/p1") == (200, b"")

            st, body = _http_call(conn, "POST", "/filter", json.dumps(_invalid_patient()).encode())
            assert st == 422
            _assert_valid_operation_outcome(body)

            st, body = _http_call(conn, "POST", "/Patient/$validate", valid_bytes)
            assert st == 200
            assert _assert_valid_operation_outcome(body)["issue"][0]["severity"] == "information"

            # Declare an oversized Content-Length without trailing body bytes so Windows Winsock
            # does not emit RST (WinError 10054) when uvicorn closes the socket on early 413.
            st, body = _http_call(
                conn,
                "POST",
                "/$validate",
                b"",
                headers={"Content-Length": "5002"},
            )
            assert st == 413
            _assert_valid_operation_outcome(body)

            # Follow-up request succeeds cleanly after 413 Connection: close (no stream desync)
            st, body = _http_call(conn, "GET", "/healthz")
            assert st == 200
            assert json.loads(body)["status"] == "ok"
        finally:
            conn.close()
    finally:
        server.should_exit = True
        thread.join(timeout=5)


@pytest.mark.skipif(sys.platform == "win32", reason="Unix domain sockets require POSIX")
def test_live_uvicorn_uds_end_to_end() -> None:
    # Keep the UDS path short so macOS AF_UNIX sun_path (104-byte limit) never overflows.
    with tempfile.TemporaryDirectory(prefix="fl-", dir="/tmp") as tmpdir:
        uds_path = str(Path(tmpdir) / "s.sock")
        app = create_app()
        uv_config = uvicorn.Config(
            app,
            uds=uds_path,
            log_level="error",
            access_log=False,
        )
        server = uvicorn.Server(uv_config)
        thread = threading.Thread(target=server.run, daemon=True)
        thread.start()

        class _UnixHTTPConnection(http.client.HTTPConnection):
            def connect(self) -> None:
                sock = socket.socket(socket.AF_UNIX, socket.SOCK_STREAM)
                sock.settimeout(self.timeout)
                sock.connect(uds_path)
                self.sock = sock

        try:
            _wait_for_server(server)
            conn = _UnixHTTPConnection("localhost", timeout=5)
            try:
                conn.request("GET", "/healthz")
                resp = conn.getresponse()
                assert resp.status == 200
                assert json.loads(resp.read())["status"] == "ok"

                conn.request(
                    "POST",
                    "/filter",
                    body=json.dumps(_valid_transaction_bundle()).encode("utf-8"),
                )
                resp = conn.getresponse()
                assert resp.status == 204
                assert resp.read() == b""

                conn.request(
                    "POST",
                    "/filter",
                    body=json.dumps(_valid_patient()).encode("utf-8"),
                    headers={"X-FHIR-Profile": US_CORE_PATIENT_URL},
                )
                resp = conn.getresponse()
                assert resp.status == 422
                oo = _assert_valid_operation_outcome(resp.read())
                assert any(US_CORE_PATIENT_URL in i["diagnostics"] for i in oo["issue"])
            finally:
                conn.close()
        finally:
            server.should_exit = True
            thread.join(timeout=5)
            if os.path.exists(uds_path):
                os.unlink(uds_path)


def test_cleanup_stale_uds_removes_only_sockets(
    tmp_path: Path, monkeypatch: pytest.MonkeyPatch
) -> None:
    # Missing path is a clean no-op
    _cleanup_stale_uds(str(tmp_path / "does-not-exist.sock"))

    # Regular file must NOT be unlinked
    regular_file = tmp_path / "regular.txt"
    regular_file.write_text("keep", encoding="utf-8")
    _cleanup_stale_uds(str(regular_file))
    assert regular_file.exists()

    # Stale socket file IS unlinked (simulated cross-platform via lstat/unlink)
    fake_sock = str(tmp_path / "stale.sock")
    unlinked: list[str] = []

    class _FakeStat:
        st_mode = stat.S_IFSOCK | 0o666

    monkeypatch.setattr(os, "lstat", lambda _p: _FakeStat())
    monkeypatch.setattr(os, "unlink", lambda p: unlinked.append(str(p)))
    _cleanup_stale_uds(fake_sock)
    assert unlinked == [fake_sock]


def test_live_uvicorn_r5_tcp_end_to_end() -> None:
    port = _free_tcp_port()
    app = create_app(ServerConfig(fhir_version="r5", tx="local"))
    uv_config = uvicorn.Config(
        app,
        host="127.0.0.1",
        port=port,
        log_level="error",
        access_log=False,
    )
    server = uvicorn.Server(uv_config)
    thread = threading.Thread(target=server.run, daemon=True)
    thread.start()
    try:
        _wait_for_server(server)
        conn = http.client.HTTPConnection("127.0.0.1", port, timeout=5)
        try:
            status, body = _http_call(conn, "GET", "/healthz")
            assert status == 200
            health = json.loads(body)
            assert health["fhir_version"] == "r5"
            assert health["resources"] == 158

            r5_inv = json.dumps({"resourceType": "InventoryItem", "status": "active"}).encode(
                "utf-8"
            )
            status, body = _http_call(conn, "POST", "/filter", body=r5_inv)
            assert status == 204
            assert body == b""

            bad_r5 = json.dumps({"resourceType": "InventoryItem", "bogus": 1}).encode("utf-8")
            status, body = _http_call(conn, "POST", "/filter", body=bad_r5)
            assert status == 422
            oo = json.loads(body)
            assert oo["resourceType"] == "OperationOutcome"
            assert validate_resource(oo, fhir_version="r5") == []
        finally:
            conn.close()
    finally:
        server.should_exit = True
        thread.join(timeout=5)
