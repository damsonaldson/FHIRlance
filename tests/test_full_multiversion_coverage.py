"""Exhaustive structural, required-field, and choice[x] sweep for R4B (141) & R5 (158) models."""

from __future__ import annotations

import importlib.util
import sys
from pathlib import Path
from typing import Any

import pytest
from pydantic import ValidationError

from fhirlance import FHIRBaseModel, get_version_bundle, validate_resource


def _load_r4_model_helpers() -> Any:
    helper_path = Path(__file__).resolve().parent / "test_full_r4_coverage.py"
    spec = importlib.util.spec_from_file_location("_test_full_r4_helpers", helper_path)
    assert spec is not None
    assert spec.loader is not None
    mod = importlib.util.module_from_spec(spec)
    sys.modules[spec.name] = mod
    spec.loader.exec_module(mod)
    return mod


_HELPERS = _load_r4_model_helpers()

_R4B_MODELS: dict[str, type[FHIRBaseModel]] = dict(get_version_bundle("r4b").resource_models)
_R5_MODELS: dict[str, type[FHIRBaseModel]] = dict(get_version_bundle("r5").resource_models)

_VERSION_ALL_CASES: list[tuple[str, str, type[FHIRBaseModel]]] = [
    *[("r4b", name, cls) for name, cls in sorted(_R4B_MODELS.items())],
    *[("r5", name, cls) for name, cls in sorted(_R5_MODELS.items())],
]


@pytest.mark.parametrize(("version", "rtype", "model_cls"), _VERSION_ALL_CASES)
def test_multiversion_resource_minimal_valid_and_strict_extras(
    version: str,
    rtype: str,
    model_cls: type[FHIRBaseModel],
) -> None:
    """Every R4B (141) and R5 (158) resource validates cleanly and rejects unknown extra fields."""
    sample = _HELPERS.build_minimal_valid(model_cls)
    validated = model_cls.model_validate(sample)
    assert getattr(validated, "resourceType", None) == rtype

    bad = {**sample, "__unknownExtraField__": "nope"}
    with pytest.raises(ValidationError):
        model_cls.model_validate(bad)
    issues = validate_resource(bad, fhir_version=version, tx="off")
    assert any("Structural[" in msg for msg in issues)


@pytest.mark.parametrize(("version", "rtype", "model_cls"), _VERSION_ALL_CASES)
def test_multiversion_resource_required_fields_and_choices(
    version: str,
    rtype: str,
    model_cls: type[FHIRBaseModel],
) -> None:
    """Every R4B/R5 resource enforces missing required fields and choice[x] exclusivity."""
    _ = (version, rtype)
    sample = _HELPERS.build_minimal_valid(model_cls)

    for field_name, field_info in model_cls.model_fields.items():
        if field_name == "resourceType" or not field_info.is_required():
            continue
        json_key = field_info.alias or field_name
        missing = {k: v for k, v in sample.items() if k != json_key}
        with pytest.raises(ValidationError):
            model_cls.model_validate(missing)

    hints = _HELPERS._get_resolved_hints(model_cls)
    for _raw_name, variants, is_req in _HELPERS.extract_model_choices(model_cls):
        if len(variants) >= 2:
            v1, v2 = variants[0], variants[1]
            k1 = model_cls.model_fields[v1].alias or v1
            k2 = model_cls.model_fields[v2].alias or v2
            dual = dict(sample)
            dual[k1] = _HELPERS.sample_value_for_field(hints[v1])
            dual[k2] = _HELPERS.sample_value_for_field(hints[v2])
            with pytest.raises(ValidationError):
                model_cls.model_validate(dual)
        if is_req and variants:
            cleared = {
                k: v
                for k, v in sample.items()
                if k not in {model_cls.model_fields[v].alias or v for v in variants}
            }
            with pytest.raises(ValidationError):
                model_cls.model_validate(cleared)


def test_multiversion_model_counts_are_complete() -> None:
    assert len(_R4B_MODELS) == 141
    assert len(_R5_MODELS) == 158
