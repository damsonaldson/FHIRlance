"""Live HL7 validator_cli.jar equivalence tests for FHIR R4B (4.3.0) and R5 (5.0.0)."""

from __future__ import annotations

import json
import os
import subprocess
from pathlib import Path
from typing import Any

import pytest

from fhirlance import get_version_bundle, validate_resource


def _find_validator_jar() -> Path | None:
    candidates = [
        Path(os.environ["FHIR_VALIDATOR_JAR"]) if os.environ.get("FHIR_VALIDATOR_JAR") else None,
        Path(__file__).resolve().parents[1] / "tools" / "validator_cli.jar",
        Path(__file__).resolve().parents[2] / "lakehouse-fhir" / "tools" / "validator_cli.jar",
    ]
    return next((p for p in candidates if p is not None and p.exists()), None)


VALIDATOR_JAR = _find_validator_jar()
R4B_EXAMPLES_DIR = Path.home() / ".fhir" / "packages" / "hl7.fhir.r4b.examples#4.3.0" / "package"
R5_EXAMPLES_DIR = Path.home() / ".fhir" / "packages" / "hl7.fhir.r5.examples#5.0.0" / "package"

_R4B_EQUIVALENCE_CASES: list[tuple[str, dict[str, Any], bool]] = [
    (
        "r4b_valid_patient",
        {
            "resourceType": "Patient",
            "id": "pat-r4b",
            "name": [{"family": "Doe", "given": ["Jane"]}],
            "gender": "female",
            "birthDate": "1990-05-15",
        },
        True,
    ),
    (
        "r4b_valid_subscription_topic",
        {
            "resourceType": "SubscriptionTopic",
            "id": "st-r4b",
            "url": "http://example.org/fhir/SubscriptionTopic/admit",
            "status": "active",
        },
        True,
    ),
    (
        "r4b_valid_regulated_auth_codeable_ref",
        {
            "resourceType": "RegulatedAuthorization",
            "id": "ra-r4b",
            "indication": {"concept": {"text": "Analgesia"}},
        },
        True,
    ),
    (
        "r4b_invalid_unknown_field",
        {"resourceType": "Patient", "id": "bad-r4b", "bogusField": 123},
        False,
    ),
    (
        "r4b_invalid_pat1_empty_contact",
        {"resourceType": "Patient", "id": "pat1-r4b", "contact": [{"gender": "female"}]},
        False,
    ),
    (
        "r4b_invalid_obs6_value_and_dar",
        {
            "resourceType": "Observation",
            "id": "obs6-r4b",
            "status": "final",
            "code": {"text": "BP"},
            "valueString": "120/80",
            "dataAbsentReason": {"text": "unknown"},
        },
        False,
    ),
    (
        "r4b_invalid_missing_required_status",
        {
            "resourceType": "SubscriptionTopic",
            "id": "st-bad-r4b",
            "url": "http://example.org/fhir/SubscriptionTopic/admit",
        },
        False,
    ),
]

_R5_EQUIVALENCE_CASES: list[tuple[str, dict[str, Any], bool]] = [
    (
        "r5_valid_patient",
        {
            "resourceType": "Patient",
            "id": "pat-r5",
            "name": [{"family": "Doe", "given": ["Jane"]}],
            "gender": "female",
            "birthDate": "1990-05-15",
        },
        True,
    ),
    (
        "r5_valid_inventory_item",
        {"resourceType": "InventoryItem", "id": "inv-r5", "status": "active"},
        True,
    ),
    (
        "r5_valid_requirements",
        {
            "resourceType": "Requirements",
            "id": "req-r5",
            "status": "active",
            "statement": [{"key": "req-1", "requirement": "Must validate R5."}],
        },
        True,
    ),
    (
        "r5_valid_subscription_topic_based",
        {
            "resourceType": "Subscription",
            "id": "sub-r5",
            "status": "active",
            "topic": "http://example.org/fhir/SubscriptionTopic/patient-admit",
            "channelType": {
                "system": "http://terminology.hl7.org/CodeSystem/subscription-channel-type",
                "code": "rest-hook",
            },
            "endpoint": "https://example.org/hook",
        },
        True,
    ),
    (
        "r5_valid_questionnaire_response",
        {
            "resourceType": "QuestionnaireResponse",
            "id": "qr-r5",
            "questionnaire": "http://example.org/fhir/Questionnaire/q1",
            "status": "completed",
        },
        True,
    ),
    (
        "r5_invalid_qr_missing_questionnaire",
        {
            "resourceType": "QuestionnaireResponse",
            "id": "qr-bad-r5",
            "status": "completed",
        },
        False,
    ),
    (
        "r5_invalid_obs6_value_attachment_and_dar",
        {
            "resourceType": "Observation",
            "id": "obs6-r5",
            "status": "final",
            "code": {"text": "Waveform"},
            "valueAttachment": {"contentType": "text/plain"},
            "dataAbsentReason": {"text": "unknown"},
        },
        False,
    ),
    (
        "r5_invalid_unknown_field",
        {"resourceType": "InventoryItem", "id": "inv-bad", "status": "active", "bogus": True},
        False,
    ),
    (
        "r5_invalid_integer64_as_json_int",
        {
            "resourceType": "Parameters",
            "id": "p-int64-bad",
            "parameter": [{"name": "n", "valueInteger64": 42}],
        },
        False,
    ),
    (
        "r5_valid_integer64_as_string",
        {
            "resourceType": "Parameters",
            "id": "p-int64-ok",
            "parameter": [{"name": "n", "valueInteger64": "9223372036854775807"}],
        },
        True,
    ),
]


_KNOWN_BROKEN_OFFICIAL_EXAMPLES: frozenset[str] = frozenset(
    {
        # HL7 R5 official example has identifier=[{"id": "123456789"}] (violates ele-1).
        "Medication-med0301.json",
    }
)


def _select_version_examples(
    version: str,
    examples_dir: Path,
) -> dict[str, dict[str, Any]]:
    """Select one clean valid official example per resourceType when examples package is cached."""
    models = get_version_bundle(version).resource_models
    examples: dict[str, dict[str, Any]] = {}
    if not examples_dir.exists():
        return examples
    remaining_lower = {rt.lower(): rt for rt in models}
    candidates = sorted(
        examples_dir.glob("*.json"),
        key=lambda p: (0 if "-example" in p.name else 1, p.name),
    )
    for p in candidates:
        if not remaining_lower:
            break
        if p.name in _KNOWN_BROKEN_OFFICIAL_EXAMPLES:
            continue
        prefix = p.stem.split("-")[0].lower()
        if prefix not in remaining_lower and "-example" in p.name:
            continue
        try:
            data = json.loads(p.read_text(encoding="utf-8"))
        except (OSError, UnicodeDecodeError, json.JSONDecodeError):
            continue
        if not isinstance(data, dict):
            continue
        rt = data.get("resourceType")
        if (
            isinstance(rt, str)
            and rt in models
            and rt not in examples
            and not validate_resource(data, fhir_version=version, tx="off")
        ):
            examples[rt] = data
            remaining_lower.pop(rt.lower(), None)
    return examples


_NON_STRUCTURAL_HL7_FRAGMENTS: tuple[str, ...] = (
    "unable to resolve",
    "terminology",
    "could not confirm",
    "no valid coding",
    "not in the value set",
    "value should be from",
    "none of the codings provided",
    "unable to find code system",
    "unable to find value set",
    "unable to find a definition",
    "unable to find resource",
    "unable to check",
    "draft code system",
    "system uri could not be determined",
    "unknown code ",
    "wrong display name",
    "hash of the data did not match",
    "hl7 implementation guides must state",
    "no cql libraries found",
    "bundled or contained reference not found",
    "cannot find reference",
    "no definition could be found for url value",
    "error in search expression",
    "is for type structuredefinition[",
    "is not known at this point",
)


def _is_structural_hl7_error(message: str) -> bool:
    """Return True when an HL7 diagnostic reflects structural/invariant validation."""
    lower = message.lower()
    if "invalid resource target type" in lower:
        return True
    return not any(fragment in lower for fragment in _NON_STRUCTURAL_HL7_FRAGMENTS)


def _run_hl7_batch(
    files_dir: Path,
    out_file: Path,
    fhir_release: str,
) -> dict[str, list[str]]:
    assert VALIDATOR_JAR is not None
    proc = subprocess.run(
        [
            "java",
            "-Xmx2g",
            "-jar",
            str(VALIDATOR_JAR),
            str(files_dir),
            "-version",
            fhir_release,
            "-tx",
            "n/a",
            "-allow-example-urls",
            "true",
            "-output",
            str(out_file),
        ],
        capture_output=True,
        text=True,
        check=False,
        timeout=600,
    )
    assert out_file.exists(), (
        f"HL7 validator ({fhir_release}) failed to produce OperationOutcome "
        f"(rc={proc.returncode}): stdout={proc.stdout[-500:]!r} stderr={proc.stderr[-500:]!r}"
    )
    bundle = json.loads(out_file.read_text(encoding="utf-8"))
    outcomes = (
        [e["resource"] for e in bundle.get("entry", []) if "resource" in e]
        if bundle.get("resourceType") == "Bundle"
        else [bundle]
    )
    results: dict[str, list[str]] = {}
    for oo in outcomes:
        file_name = ""
        for ext in oo.get("extension", []):
            if str(ext.get("url", "")).endswith("operationoutcome-file"):
                file_name = Path(str(ext["valueString"])).name
        if not file_name:
            continue
        results[file_name] = [
            issue.get("diagnostics") or issue.get("details", {}).get("text", "error")
            for issue in oo.get("issue", [])
            if issue.get("severity") in ("error", "fatal")
        ]
    return results


@pytest.mark.parametrize(("name", "payload", "expected_valid"), _R4B_EQUIVALENCE_CASES)
def test_r4b_equivalence_cases_offline(
    name: str, payload: dict[str, Any], expected_valid: bool
) -> None:
    issues = validate_resource(payload, fhir_version="r4b", tx="off")
    assert (len(issues) == 0) is expected_valid, f"{name}: {issues}"


@pytest.mark.parametrize(("name", "payload", "expected_valid"), _R5_EQUIVALENCE_CASES)
def test_r5_equivalence_cases_offline(
    name: str, payload: dict[str, Any], expected_valid: bool
) -> None:
    issues = validate_resource(payload, fhir_version="r5", tx="off")
    assert (len(issues) == 0) is expected_valid, f"{name}: {issues}"


@pytest.mark.hl7_live
@pytest.mark.skipif(VALIDATOR_JAR is None, reason="validator_cli.jar not found")
@pytest.mark.parametrize(
    ("version", "fhir_release", "cases", "examples_dir"),
    [
        ("r4b", "4.3.0", _R4B_EQUIVALENCE_CASES, R4B_EXAMPLES_DIR),
        ("r5", "5.0.0", _R5_EQUIVALENCE_CASES, R5_EXAMPLES_DIR),
    ],
)
def test_live_hl7_multiversion_batch_equivalence(
    version: str,
    fhir_release: str,
    cases: list[tuple[str, dict[str, Any], bool]],
    examples_dir: Path,
    tmp_path: Path,
) -> None:
    """Verify live HL7 validator_cli.jar parity for R4B (4.3.0) and R5 (5.0.0)."""
    batch_dir = tmp_path / f"batch_{version}"
    batch_dir.mkdir()

    expected_by_file: dict[str, tuple[bool, list[str]]] = {}
    for name, payload, expected_valid in cases:
        fname = f"{name}.json"
        (batch_dir / fname).write_text(json.dumps(payload), encoding="utf-8")
        py_issues = validate_resource(payload, fhir_version=version, tx="off")
        assert (len(py_issues) == 0) is expected_valid, f"{name}: {py_issues}"
        expected_by_file[fname] = (expected_valid, py_issues)

    for rtype, example in _select_version_examples(version, examples_dir).items():
        fname = f"example_{rtype}.json"
        (batch_dir / fname).write_text(json.dumps(example), encoding="utf-8")
        py_issues = validate_resource(example, fhir_version=version, tx="off")
        expected_by_file[fname] = (len(py_issues) == 0, py_issues)

    hl7_results = _run_hl7_batch(batch_dir, tmp_path / f"oo_{version}.json", fhir_release)
    mismatches: list[str] = []
    for fname, (py_valid, py_issues) in expected_by_file.items():
        if fname not in hl7_results:
            mismatches.append(f"{fname}: missing from HL7 validator output")
            continue
        raw_hl7_errors = hl7_results[fname]
        relevant_hl7_errors = (
            [msg for msg in raw_hl7_errors if _is_structural_hl7_error(msg)]
            if fname.startswith("example_")
            else raw_hl7_errors
        )
        hl7_valid = len(relevant_hl7_errors) == 0
        if py_valid != hl7_valid:
            mismatches.append(
                f"{fname}: py_valid={py_valid} vs hl7_valid={hl7_valid} "
                f"| py={py_issues[:2]} | hl7={relevant_hl7_errors[:2]}"
            )
    assert not mismatches, f"{version.upper()} HL7 equivalence mismatches:\n" + "\n".join(
        mismatches[:20]
    )
