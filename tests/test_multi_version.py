"""Comprehensive tests for Tier 4 multi-version FHIR (R4, R4B, R5) support."""

from __future__ import annotations

import asyncio
import io
import json
import subprocess
import sys
import tarfile
from pathlib import Path
from typing import Any

import pytest
from pydantic import BaseModel, ValidationError

from fhirlance import (
    DEFAULT_FHIR_VERSION,
    SUPPORTED_FHIR_VERSIONS,
    ConceptMapRegistry,
    ServerConfig,
    TranslateRequest,
    create_app,
    detect_ig_fhir_version,
    get_version_bundle,
    load_raw_ig_extensions,
    load_raw_ig_profiles,
    normalize_fhir_version,
    parse_tx_options,
    resolve_effective_fhir_version,
    stream_validate_dataset,
    translate_code,
    validate_dataset,
    validate_resource,
    validate_to_operation_outcome,
)
from fhirlance.base import FHIRInteger64
from fhirlance.cli import main as cli_main
from fhirlance.formatters import dataset_to_sarif
from fhirlance.ig_loader import clear_ig_cache, load_compiled_ig_bundle, register_ig
from fhirlance.pkg_manager import read_package_fhir_versions
from fhirlance.versions import (
    default_tx_server_for_version,
    get_compiled_profiles,
    try_normalize_fhir_version,
)


def _make_ig_dir(
    root: Path,
    name: str,
    fhir_versions: list[str] | str,
    sds: list[dict[str, Any]] | None = None,
) -> Path:
    pkg_dir = root / name / "package"
    pkg_dir.mkdir(parents=True, exist_ok=True)
    manifest: dict[str, Any] = {"name": name, "version": "1.0.0"}
    if isinstance(fhir_versions, list):
        manifest["fhirVersions"] = fhir_versions
    else:
        manifest["fhirVersion"] = fhir_versions
    (pkg_dir / "package.json").write_text(json.dumps(manifest), encoding="utf-8")
    for idx, sd in enumerate(sds or ()):
        (pkg_dir / f"StructureDefinition-{idx}.json").write_text(json.dumps(sd), encoding="utf-8")
    return root / name


def _make_ig_tgz(
    root: Path,
    filename: str,
    fhir_versions: list[str],
    sds: list[dict[str, Any]] | None = None,
) -> Path:
    tgz_path = root / filename
    with tarfile.open(tgz_path, "w:gz") as tar:
        manifest_bytes = json.dumps(
            {
                "name": filename.removesuffix(".tgz"),
                "version": "1.0.0",
                "fhirVersions": fhir_versions,
            }
        ).encode("utf-8")
        info = tarfile.TarInfo("package/package.json")
        info.size = len(manifest_bytes)
        tar.addfile(info, io.BytesIO(manifest_bytes))
        for idx, sd in enumerate(sds or ()):
            sd_bytes = json.dumps(sd).encode("utf-8")
            sd_info = tarfile.TarInfo(f"package/StructureDefinition-{idx}.json")
            sd_info.size = len(sd_bytes)
            tar.addfile(sd_info, io.BytesIO(sd_bytes))
    return tgz_path


def _asgi_request(
    app: Any,
    method: str,
    path: str,
    body: bytes = b"",
    query_string: bytes = b"",
) -> tuple[int, dict[bytes, bytes], bytes]:
    async def _run() -> tuple[int, dict[bytes, bytes], bytes]:
        sent = False
        status = 0
        headers: dict[bytes, bytes] = {}
        chunks: list[bytes] = []

        async def receive() -> dict[str, Any]:
            nonlocal sent
            if not sent:
                sent = True
                return {"type": "http.request", "body": body, "more_body": False}
            return {"type": "http.disconnect"}

        async def send(msg: dict[str, Any]) -> None:
            nonlocal status, headers
            if msg["type"] == "http.response.start":
                status = msg["status"]
                headers = dict(msg.get("headers", ()))
            elif msg["type"] == "http.response.body":
                chunks.append(msg.get("body", b""))

        scope = {
            "type": "http",
            "asgi": {"version": "3.0"},
            "http_version": "1.1",
            "method": method,
            "path": path,
            "query_string": query_string,
            "headers": [(b"content-type", b"application/fhir+json")],
        }
        await app(scope, receive, send)
        return status, headers, b"".join(chunks)

    return asyncio.run(_run())


def test_version_normalization_and_defaults() -> None:
    assert DEFAULT_FHIR_VERSION == "r4"
    assert SUPPORTED_FHIR_VERSIONS == ("r4", "r4b", "r5")

    assert normalize_fhir_version(None) == "r4"
    assert normalize_fhir_version("r4") == "r4"
    assert normalize_fhir_version("R4") == "r4"
    assert normalize_fhir_version("4.0") == "r4"
    assert normalize_fhir_version("4.0.1") == "r4"
    assert normalize_fhir_version("4.0.2") == "r4"
    assert normalize_fhir_version("r4b") == "r4b"
    assert normalize_fhir_version("4.3") == "r4b"
    assert normalize_fhir_version("4.3.0") == "r4b"
    assert normalize_fhir_version("4.3.0-snapshot1") == "r4b"
    assert normalize_fhir_version("r5") == "r5"
    assert normalize_fhir_version("5.0") == "r5"
    assert normalize_fhir_version("5.0.0") == "r5"
    assert normalize_fhir_version("5.0.0-ballot") == "r5"

    assert try_normalize_fhir_version(None) is None
    assert try_normalize_fhir_version("   ") is None
    assert try_normalize_fhir_version("3.0.2") is None
    with pytest.raises(ValueError, match="Unsupported FHIR version"):
        normalize_fhir_version("stu3")

    assert default_tx_server_for_version("r4") == "https://tx.fhir.org/r4"
    assert default_tx_server_for_version("r4b") == "https://tx.fhir.org/r4b"
    assert default_tx_server_for_version("r5") == "https://tx.fhir.org/r5"


def test_lazy_loading_does_not_import_r4b_or_r5_on_default_import() -> None:
    script = (
        "import sys, fhirlance; "
        "assert 'fhirlance.r4b' not in sys.modules; "
        "assert 'fhirlance.r5' not in sys.modules; "
        "assert 'fhirlance.r4b.resources' not in sys.modules; "
        "assert 'fhirlance.r5.resources' not in sys.modules; "
        "from fhirlance.resources import Patient, RESOURCE_MODELS; "
        "from fhirlance.types import CodeableConcept, SimpleQuantity; "
        "from fhirlance.profiles import PROFILE_CONSTRAINTS; "
        "assert len(RESOURCE_MODELS) == 146; "
        "assert Patient is not None and CodeableConcept is not None; "
        "assert SimpleQuantity is not None; "
        "assert len(PROFILE_CONSTRAINTS) >= 180"
    )
    proc = subprocess.run(
        [sys.executable, "-c", script],
        check=True,
        capture_output=True,
        text=True,
    )
    assert proc.returncode == 0


def test_version_bundles_have_expected_resource_counts() -> None:
    r4 = get_version_bundle("r4")
    r4b = get_version_bundle("r4b")
    r5 = get_version_bundle("r5")

    assert len(r4.resource_models) == 146
    assert len(r4b.resource_models) == 141
    assert len(r5.resource_models) == 158
    assert r4.fhir_release == "4.0.1"
    assert r4b.fhir_release == "4.3.0"
    assert r5.fhir_release == "5.0.0"


def test_fhir_integer64_primitive_validation() -> None:
    class _Int64Holder(BaseModel):
        val: FHIRInteger64

    assert _Int64Holder(val="0").val == "0"
    assert _Int64Holder(val="+42").val == "+42"
    assert _Int64Holder(val="-9223372036854775808").val == "-9223372036854775808"
    assert _Int64Holder(val="9223372036854775807").val == "9223372036854775807"

    for bad in (42, "-0", "01", "abc", "9223372036854775808", "-9223372036854775809"):
        with pytest.raises(ValidationError):
            _Int64Holder.model_validate({"val": bad})


def test_r4b_only_resources_and_codeable_reference() -> None:
    sub_topic = {
        "resourceType": "SubscriptionTopic",
        "url": "http://example.org/fhir/SubscriptionTopic/encounter-start",
        "status": "active",
    }
    assert validate_resource(sub_topic, fhir_version="r4b") == []
    r4_issues = validate_resource(sub_topic, fhir_version="r4")
    assert any("Unknown FHIR R4 resourceType: 'SubscriptionTopic'" in msg for msg in r4_issues)

    # R4B CodeableReference on NutritionProduct / Ingredient
    reg_auth = {
        "resourceType": "RegulatedAuthorization",
        "id": "ra-1",
        "indication": {"concept": {"text": "Pain relief"}},
    }
    assert validate_resource(reg_auth, fhir_version="r4b") == []


def test_r5_only_resources_invariants_and_terminology() -> None:
    inv_item = {
        "resourceType": "InventoryItem",
        "id": "inv-1",
        "status": "active",
    }
    assert validate_resource(inv_item, fhir_version="r5") == []
    assert any(
        "Unknown FHIR R4 resourceType: 'InventoryItem'" in msg
        for msg in validate_resource(inv_item)
    )
    assert any(
        "Unknown FHIR R4B resourceType: 'InventoryItem'" in msg
        for msg in validate_resource(inv_item, fhir_version="r4b")
    )

    # R5 topic-based Subscription must NOT trigger R4 criteria-based sub-* invariants
    r5_sub = {
        "resourceType": "Subscription",
        "id": "sub-r5",
        "status": "active",
        "topic": "http://example.org/fhir/SubscriptionTopic/patient-admit",
        "channelType": {
            "system": "http://terminology.hl7.org/CodeSystem/subscription-channel-type",
            "code": "rest-hook",
        },
        "endpoint": "https://example.org/hook",
    }
    assert validate_resource(r5_sub, fhir_version="r5") == []

    # R5 Observation with valueAttachment + dataAbsentReason triggers obs-6
    r5_obs = {
        "resourceType": "Observation",
        "status": "final",
        "code": {"text": "Waveform"},
        "valueAttachment": {"contentType": "text/plain"},
        "dataAbsentReason": {"text": "unknown"},
    }
    obs_issues = validate_resource(r5_obs, fhir_version="r5")
    assert any("obs-6" in msg for msg in obs_issues)

    # Terminology default TX server dispatch
    assert parse_tx_options("remote", fhir_version="r4b").server == "https://tx.fhir.org/r4b"
    assert parse_tx_options("remote", fhir_version="r5").server == "https://tx.fhir.org/r5"


def test_r5_concept_map_and_questionnaire_support() -> None:
    r5_cm = {
        "resourceType": "ConceptMap",
        "url": "http://example.org/fhir/ConceptMap/r5-demo",
        "status": "active",
        "sourceScopeUri": "http://example.org/vs/src",
        "targetScopeUri": "http://example.org/vs/tgt",
        "group": [
            {
                "source": "http://example.org/cs/src",
                "target": "http://example.org/cs/tgt",
                "element": [
                    {
                        "code": "A1",
                        "target": [{"code": "B1", "relationship": "equivalent"}],
                    }
                ],
            }
        ],
    }
    reg = ConceptMapRegistry()
    spec = reg.register_dict(r5_cm)
    assert spec is not None
    assert spec.source_uri == "http://example.org/vs/src"
    res = translate_code(
        TranslateRequest(
            system="http://example.org/cs/src",
            code="A1",
            url="http://example.org/fhir/ConceptMap/r5-demo",
        ),
        registry=reg,
    )
    assert res.result is True
    assert res.matches[0].code == "B1"
    assert res.matches[0].equivalence == "equivalent"

    # R5 Questionnaire with 'coding' item type
    q_r5 = {
        "resourceType": "Questionnaire",
        "status": "active",
        "item": [
            {
                "linkId": "q1",
                "type": "coding",
                "answerOption": [
                    {"valueCoding": {"system": "http://example.org/cs", "code": "yes"}}
                ],
            }
        ],
    }
    qr_r5 = {
        "resourceType": "QuestionnaireResponse",
        "questionnaire": "http://example.org/fhir/Questionnaire/r5-q",
        "status": "completed",
        "item": [
            {
                "linkId": "q1",
                "answer": [{"valueCoding": {"system": "http://example.org/cs", "code": "yes"}}],
            }
        ],
    }
    assert validate_resource(q_r5, fhir_version="r5") == []
    assert validate_resource(qr_r5, fhir_version="r5", questionnaire_resource=q_r5) == []


def test_ig_auto_detection_from_package_json_and_mismatch(tmp_path: Path) -> None:
    clear_ig_cache()
    r5_profile = {
        "resourceType": "StructureDefinition",
        "url": "http://example.org/fhir/StructureDefinition/r5-inventory",
        "name": "R5Inventory",
        "status": "active",
        "fhirVersion": "5.0.0",
        "kind": "resource",
        "abstract": False,
        "type": "InventoryItem",
        "baseDefinition": "http://hl7.org/fhir/StructureDefinition/InventoryItem",
        "derivation": "constraint",
        "differential": {
            "element": [
                {"id": "InventoryItem", "path": "InventoryItem"},
                {"id": "InventoryItem.description", "path": "InventoryItem.description", "min": 1},
            ]
        },
    }
    r5_ig = _make_ig_dir(tmp_path, "example.r5.ig", ["5.0.0"], [r5_profile])
    r4b_tgz = _make_ig_tgz(tmp_path, "example.r4b.ig.tgz", ["4.3.0"])
    r4_ig = _make_ig_dir(tmp_path, "example.r4.ig", "4.0.1")
    multi_ig = _make_ig_dir(tmp_path, "example.multi.ig", ["4.0.1", "4.3.0"])
    sd_json = tmp_path / "standalone-r5.json"
    sd_json.write_text(json.dumps(r5_profile), encoding="utf-8")

    assert read_package_fhir_versions(r5_ig) == ["5.0.0"]
    assert read_package_fhir_versions(r4b_tgz) == ["4.3.0"]
    assert read_package_fhir_versions(r4_ig) == ["4.0.1"]
    assert detect_ig_fhir_version(r5_ig) == "r5"
    assert detect_ig_fhir_version(r4b_tgz) == "r4b"
    assert detect_ig_fhir_version(sd_json) == "r5"
    assert detect_ig_fhir_version(multi_ig) == "r4"

    # Multi-version IG compatible with both r4 and r4b
    assert resolve_effective_fhir_version("r4b", [multi_ig]) == "r4b"

    # Conflicting IGs raise ValueError
    with pytest.raises(ValueError, match="Conflicting FHIR versions"):
        detect_ig_fhir_version([r4_ig, r5_ig])

    # Explicit mismatch fails fast
    with pytest.raises(ValueError, match="FHIR version mismatch"):
        resolve_effective_fhir_version("r5", [r4_ig])

    # Auto-detect R5 during validate_resource + enforce R5 IG profile
    inv_missing_desc = {
        "resourceType": "InventoryItem",
        "meta": {"profile": ["http://example.org/fhir/StructureDefinition/r5-inventory"]},
        "status": "active",
    }
    issues = validate_resource(inv_missing_desc, ig_sources=[r5_ig])
    assert any("InventoryItem.description" in msg for msg in issues)

    inv_valid = {**inv_missing_desc, "description": {"description": "Sterile gauze"}}
    assert validate_resource(inv_valid, ig_sources=[r5_ig]) == []

    # Direct loader APIs with fhir_version="r5"
    raw_profs = load_raw_ig_profiles([r5_ig], fhir_version="r5")
    assert "http://example.org/fhir/StructureDefinition/r5-inventory" in raw_profs
    assert load_raw_ig_extensions([r5_ig], fhir_version="r5") is not None
    profs, exts = load_compiled_ig_bundle([r5_ig], fhir_version="r5")
    assert "http://example.org/fhir/StructureDefinition/r5-inventory" in profs
    assert exts is not None
    reg_profs = register_ig([r5_ig], fhir_version="r5")
    assert "http://example.org/fhir/StructureDefinition/r5-inventory" in reg_profs
    clear_ig_cache()


def test_ig_cache_reset_and_unsupported_fhir_version(tmp_path: Path) -> None:
    clear_ig_cache()
    r5_profile = {
        "resourceType": "StructureDefinition",
        "url": "http://example.org/fhir/StructureDefinition/r5-reset-check",
        "name": "R5ResetCheck",
        "status": "active",
        "fhirVersion": "5.0.0",
        "kind": "resource",
        "abstract": False,
        "type": "InventoryItem",
        "baseDefinition": "http://hl7.org/fhir/StructureDefinition/InventoryItem",
        "derivation": "constraint",
        "differential": {"element": [{"id": "InventoryItem", "path": "InventoryItem"}]},
    }
    r5_ig = _make_ig_dir(tmp_path, "example.r5.reset", ["5.0.0"], [r5_profile])
    register_ig([r5_ig], fhir_version="r5")
    assert "http://example.org/fhir/StructureDefinition/r5-reset-check" in get_compiled_profiles(
        "r5"
    )
    clear_ig_cache()
    assert (
        "http://example.org/fhir/StructureDefinition/r5-reset-check"
        not in get_compiled_profiles("r5")
    )

    stu3_ig = _make_ig_dir(tmp_path, "example.stu3.ig", ["3.0.2"])
    with pytest.raises(ValueError, match="Unsupported FHIR version"):
        detect_ig_fhir_version(stu3_ig)


def test_cli_dataset_stream_and_formatters_multi_version(
    tmp_path: Path, capsys: pytest.CaptureFixture[str]
) -> None:
    r5_file = tmp_path / "inventory.json"
    r5_file.write_text(
        json.dumps({"resourceType": "InventoryItem", "status": "active"}),
        encoding="utf-8",
    )
    r5_ndjson = tmp_path / "inventory.ndjson"
    r5_ndjson.write_text(
        json.dumps({"resourceType": "InventoryItem", "status": "active"}) + "\n",
        encoding="utf-8",
    )
    r4_ig = _make_ig_dir(tmp_path, "r4.ig", ["4.0.1"])

    # CLI batch mode
    assert cli_main([str(r5_file), "--fhir-version", "r5"]) == 0
    assert cli_main([str(r5_file)]) == 1  # default R4 rejects InventoryItem

    # CLI stream mode
    assert cli_main([str(r5_ndjson), "--stream", "--fhir-version", "r5", "--format", "json"]) == 0
    stream_out = capsys.readouterr().out
    assert '"valid": true' in stream_out

    # CLI fail-fast on version mismatch -> exit code 2
    assert cli_main([str(r5_file), "--fhir-version", "r5", "-ig", str(r4_ig)]) == 2
    assert cli_main([str(r5_ndjson), "--stream", "--fhir-version", "r5", "-ig", str(r4_ig)]) == 2

    # Dataset & stream Python APIs
    report = validate_dataset(r5_file, fhir_version="r5")
    assert report["valid_resources"] == 1
    streamed = list(stream_validate_dataset(r5_ndjson, fhir_version="r5"))
    assert len(streamed) == 1
    assert streamed[0].valid

    # OperationOutcome & SARIF classification for unknown R5 type
    oo = validate_to_operation_outcome({"resourceType": "NotARealType"}, fhir_version="r5")
    assert "Unknown FHIR R5 resourceType" in oo["issue"][0]["diagnostics"]
    bad_file = tmp_path / "bad.json"
    bad_file.write_text(json.dumps({"resourceType": "NotARealType"}), encoding="utf-8")
    sarif = dataset_to_sarif(validate_dataset(bad_file, fhir_version="r5"))
    assert sarif["runs"][0]["results"][0]["ruleId"] == "FHIR001-Structural"


def test_server_multi_version_r5_and_auto_detect(tmp_path: Path) -> None:
    cfg = ServerConfig(fhir_version="r5", tx="local")
    roundtrip = ServerConfig.from_json(cfg.to_json())
    assert roundtrip == cfg
    assert roundtrip.validate().server == "https://tx.fhir.org/r5"

    app = create_app(cfg)
    status, _, body = _asgi_request(app, "GET", "/healthz")
    assert status == 200
    health = json.loads(body)
    assert health["fhir_version"] == "r5"
    assert health["resources"] == 158

    status, _, body = _asgi_request(app, "GET", "/igs")
    assert status == 200
    igs_info = json.loads(body)
    assert igs_info["fhir_version"] == "r5"
    assert igs_info["resource_count"] == 158

    payload = json.dumps({"resourceType": "InventoryItem", "status": "active"}).encode("utf-8")
    status, _, _ = _asgi_request(app, "POST", "/filter", body=payload)
    assert status == 204

    status, _, body = _asgi_request(app, "POST", "/InventoryItem/$validate", body=payload)
    assert status == 200
    oo = json.loads(body)
    assert oo["issue"][0]["severity"] == "information"

    status, _, body = _asgi_request(app, "POST", "/BogusType/$validate", body=payload)
    assert status == 404
    assert "Unknown FHIR R5 resourceType" in json.loads(body)["issue"][0]["diagnostics"]

    # Auto-detect R4B in server from -ig
    r4b_ig = _make_ig_dir(tmp_path, "srv.r4b.ig", ["4.3.0"])
    app_r4b = create_app(ServerConfig(ig_sources=(str(r4b_ig),)))
    assert app_r4b.fhir_version == "r4b"
    assert app_r4b.tx_options.server == "https://tx.fhir.org/r4b"
