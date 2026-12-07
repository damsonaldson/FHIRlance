"""Unit tests for StructureDefinition model and profile codegen helpers."""

from __future__ import annotations

import ast
import importlib.util
import json
import sys
from pathlib import Path
from typing import Any

import pytest


def _load_codegen_module() -> Any:
    script_path = Path(__file__).resolve().parents[1] / "scripts" / "generate_models.py"
    spec = importlib.util.spec_from_file_location("generate_models", script_path)
    assert spec is not None
    assert spec.loader is not None
    module = importlib.util.module_from_spec(spec)
    sys.modules[spec.name] = module
    spec.loader.exec_module(module)
    return module


def test_codegen_safe_field_name_and_pascal_case() -> None:
    mod = _load_codegen_module()
    assert mod._safe_field_name("class") == ("class_", "class")
    assert mod._safe_field_name("_internal") == ("_internal_", "_internal")
    assert mod._safe_field_name("status") == ("status", None)
    assert mod._pascal_from_path("Patient.contact.name") == "PatientContactName"


def test_codegen_profile_inheritance_merges_parent_and_child() -> None:
    mod = _load_codegen_module()
    profiles = {
        "http://example.org/base": {
            "base_type": "Observation",
            "base_definition": None,
            "required": ["Observation.status"],
            "forbidden": ["Observation.comment"],
            "max_one": ["Observation.status"],
            "fixed": {"Observation.status": "final"},
            "pattern": {},
            "type_narrowing": {"Observation.effective[x]": ["dateTime", "Period"]},
            "target_types": {"Observation.subject": ["Patient"]},
            "bindings": {},
            "slices": [{"path": "Observation.category", "min": 1, "matchers": {}}],
        },
        "http://example.org/child": {
            "base_type": "Observation",
            "base_definition": "http://example.org/base",
            "required": ["Observation.code"],
            "forbidden": [],
            "max_one": [],
            "fixed": {},
            "pattern": {"Observation.code": {"coding": [{"system": "http://loinc.org"}]}},
            "type_narrowing": {"Observation.effective[x]": ["dateTime"]},
            "target_types": {},
            "bindings": {},
            "slices": [],
        },
    }
    resolved = mod._resolve_all_profiles(profiles)
    child = resolved["http://example.org/child"]
    assert child["required"] == ["Observation.code", "Observation.status"]
    assert child["forbidden"] == ["Observation.comment"]
    assert child["fixed"] == {"Observation.status": "final"}
    assert child["type_narrowing"] == {"Observation.effective[x]": ["dateTime"]}
    assert len(child["slices"]) == 1


def test_codegen_builds_resource_model_with_choice_and_backbone() -> None:
    mod = _load_codegen_module()
    sd = {
        "id": "SampleRes",
        "snapshot": {
            "element": [
                {"path": "SampleRes"},
                {"path": "SampleRes.status", "min": 1, "max": "1", "type": [{"code": "code"}]},
                {
                    "path": "SampleRes.value[x]",
                    "min": 0,
                    "max": "1",
                    "type": [{"code": "string"}, {"code": "integer"}],
                },
                {
                    "path": "SampleRes.item",
                    "min": 0,
                    "max": "*",
                    "type": [{"code": "BackboneElement"}],
                },
                {
                    "path": "SampleRes.item.label",
                    "min": 1,
                    "max": "1",
                    "type": [{"code": "string"}],
                },
            ]
        },
    }
    emitted, root_name = mod._build_models_from_sd(sd, {}, set(), is_resource_pkg=True)
    rendered = "\n".join(emitted)
    assert root_name == "SampleRes"
    assert "class SampleResItem(FHIRBaseModel):" in rendered
    assert "class SampleRes(FHIRBaseModel):" in rendered
    assert "resourceType: Literal['SampleRes']" in rendered
    assert "valueString: FHIRString | None = None" in rendered
    assert "valueInteger: FHIRInteger | None = None" in rendered
    assert "def _check_choices" in rendered


def test_codegen_extracts_and_merges_constraints_and_preferred_bindings(tmp_path: Path) -> None:
    mod = _load_codegen_module()
    sd_parent = {
        "type": "Observation",
        "differential": {
            "element": [
                {
                    "path": "Observation",
                    "constraint": [
                        {
                            "key": "ele-1",
                            "severity": "error",
                            "human": "All FHIR elements must have a @value or children",
                            "expression": "hasValue() or (children().count() > id.count())",
                        },
                        {
                            "key": "obs-parent",
                            "severity": "warning",
                            "human": "Parent rule",
                            "expression": "status.exists()",
                        },
                    ],
                },
                {
                    "path": "Observation.category",
                    "binding": {
                        "strength": "preferred",
                        "valueSet": "http://example.org/vs/pref|1.0",
                    },
                },
            ]
        },
    }
    sd_child = {
        "type": "Observation",
        "baseDefinition": "http://example.org/parent",
        "differential": {
            "element": [
                {
                    "path": "Observation",
                    "constraint": [
                        {
                            "key": "obs-parent",
                            "severity": "error",
                            "human": "Overridden parent rule",
                            "expression": "status.exists()",
                        },
                        {
                            "key": "obs-empty",
                            "severity": "error",
                            "human": "No expression",
                            "expression": "",
                        },
                    ],
                },
                {
                    "path": "Observation.code",
                    "binding": {
                        "strength": "extensible",
                        "valueSet": "http://example.org/vs/ext",
                    },
                },
            ]
        },
    }
    profiles = {
        "http://example.org/parent": mod._extract_profile_spec(sd_parent, {}, {}),
        "http://example.org/child": mod._extract_profile_spec(sd_child, {}, {}),
    }
    resolved = mod._resolve_all_profiles(profiles)
    child = resolved["http://example.org/child"]
    assert child["preferred_bindings"] == {"category": "http://example.org/vs/pref"}
    assert child["binding_specs"] == {
        "code": {"strength": "extensible", "value_set": "http://example.org/vs/ext"}
    }
    assert child["constraints"] == [
        {
            "key": "obs-parent",
            "severity": "error",
            "human": "Overridden parent rule",
            "expression": "status.exists()",
            "path": "Observation",
        }
    ]

    r4_sd = {
        "id": "DemoRes",
        "kind": "resource",
        "abstract": False,
        "derivation": "specialization",
        "snapshot": {
            "element": [
                {
                    "path": "DemoRes",
                    "constraint": [
                        {
                            "key": "dom-6",
                            "severity": "warning",
                            "human": "Best practice",
                            "expression": "text.exists()",
                        },
                        {
                            "key": "demo-1",
                            "severity": "error",
                            "human": "Demo rule",
                            "expression": "code.exists()",
                        },
                    ],
                },
                {
                    "path": "DemoRes.language",
                    "binding": {
                        "strength": "preferred",
                        "valueSet": "http://hl7.org/fhir/ValueSet/languages|4.0.1",
                    },
                },
            ]
        },
    }
    (tmp_path / "StructureDefinition-DemoRes.json").write_text(json.dumps(r4_sd), encoding="utf-8")
    assert mod._extract_preferred_resource_bindings(tmp_path) == {
        "DemoRes": {"language": "http://hl7.org/fhir/ValueSet/languages"}
    }
    assert mod._extract_base_resource_constraints(tmp_path) == {
        "DemoRes": [
            {
                "key": "demo-1",
                "severity": "error",
                "human": "Demo rule",
                "expression": "code.exists()",
                "path": "DemoRes",
            }
        ]
    }


def test_codegen_simple_quantity_mapping() -> None:
    mod = _load_codegen_module()
    sd = {
        "id": "DoseRes",
        "snapshot": {
            "element": [
                {"path": "DoseRes"},
                {
                    "path": "DoseRes.dose",
                    "min": 0,
                    "max": "1",
                    "type": [
                        {
                            "code": "Quantity",
                            "profile": ["http://hl7.org/fhir/StructureDefinition/SimpleQuantity"],
                        }
                    ],
                },
                {
                    "path": "DoseRes.val[x]",
                    "min": 0,
                    "max": "1",
                    "type": [
                        {
                            "code": "Quantity",
                            "profile": [
                                "http://hl7.org/fhir/StructureDefinition/SimpleQuantity|4.0.1"
                            ],
                        },
                        {"code": "string"},
                    ],
                },
            ]
        },
    }
    emitted, _ = mod._build_models_from_sd(
        sd, {}, {"Quantity", "SimpleQuantity"}, is_resource_pkg=True
    )
    rendered = "\n".join(emitted)
    assert "dose: fhir_types.SimpleQuantity | None = None" in rendered
    assert "valQuantity: fhir_types.SimpleQuantity | None = None" in rendered
    assert "valString: FHIRString | None = None" in rendered


def test_codegen_extracts_bounds_profiles_and_must_support() -> None:
    mod = _load_codegen_module()
    sd_parent = {
        "type": "Observation",
        "differential": {
            "element": [
                {"path": "Observation.code", "mustSupport": True},
                {"path": "Observation.note", "mustSupport": True},
                {
                    "path": "Observation.category",
                    "id": "Observation.category:slice",
                    "mustSupport": True,
                },
                {"path": "Observation.valueString", "maxLength": 100},
                {"path": "Observation.valueInteger", "minValueInteger": 0, "maxValueInteger": 120},
                {
                    "path": "Observation.value[x]",
                    "type": [
                        {
                            "code": "Quantity",
                            "profile": [
                                "http://hl7.org/fhir/uv/ips/StructureDefinition/Quantity-uv-ips|1.0.0"
                            ],
                        },
                        {
                            "code": "Extension",
                            "profile": ["http://example.org/ext"],
                        },
                    ],
                },
            ]
        },
    }
    sd_child = {
        "type": "Observation",
        "baseDefinition": "http://example.org/parent",
        "differential": {
            "element": [
                {"path": "Observation.note", "max": "0", "mustSupport": True},
                {"path": "Observation.status", "mustSupport": True},
                {"path": "Observation.valueString", "maxLength": 50},
                {"path": "Observation.comment", "maxLength": 1048576},
                {"path": "Observation.valueInteger", "minValueInteger": 10, "maxValueInteger": 200},
            ]
        },
    }
    profiles = {
        "http://example.org/parent": mod._extract_profile_spec(sd_parent, {}, {}),
        "http://example.org/child": mod._extract_profile_spec(sd_child, {}, {}),
    }
    resolved = mod._resolve_all_profiles(profiles)
    child = resolved["http://example.org/child"]
    assert child["must_support"] == ["Observation.code", "Observation.status"]
    assert child["max_length"] == {"Observation.valueString": 50}
    assert child["min_values"] == {"Observation.valueInteger": 10}
    assert child["max_values"] == {"Observation.valueInteger": 120}
    assert child["element_profiles"] == {
        "Observation.valueQuantity": [
            "http://hl7.org/fhir/uv/ips/StructureDefinition/Quantity-uv-ips"
        ]
    }


def _patch_codegen_pipeline(
    mod: Any,
    monkeypatch: pytest.MonkeyPatch,
    tmp_path: Path,
    rendered: dict[str, str],
) -> None:
    r4_pkg = tmp_path / "r4_pkg"
    r4_pkg.mkdir()
    out_dir = tmp_path / "out"
    (out_dir / "r4").mkdir(parents=True)

    monkeypatch.setattr(mod, "R4_PKG", r4_pkg)
    monkeypatch.setattr(mod, "OUT_DIR", out_dir)
    monkeypatch.setattr(mod, "_load_complete_code_systems", lambda _pkgs: ({}, {}))
    monkeypatch.setattr(mod, "_load_all_value_sets", lambda _pkgs, _cs, _h: {})
    monkeypatch.setattr(mod, "_glob_json", lambda _pkg, _prefix: [])
    monkeypatch.setattr(mod, "_render_complex_types", lambda *_a, **_kw: rendered["types.py"])
    monkeypatch.setattr(mod, "_render_resources", lambda *_a, **_kw: (rendered["resources.py"], []))
    monkeypatch.setattr(mod, "_extract_base_resource_bindings", lambda _pkg: {})
    monkeypatch.setattr(mod, "_extract_complex_type_bindings", lambda _pkg, _vs: {})
    monkeypatch.setattr(mod, "_extract_preferred_resource_bindings", lambda _pkg: {})
    monkeypatch.setattr(mod, "_extract_base_resource_constraints", lambda *_a, **_kw: {})
    monkeypatch.setattr(
        mod, "_generate_all_ig_profiles", lambda *_a, **_kw: rendered["profiles.py"]
    )


def test_codegen_check_in_sync_returns_zero(
    monkeypatch: pytest.MonkeyPatch, tmp_path: Path, capsys: pytest.CaptureFixture[str]
) -> None:
    mod = _load_codegen_module()
    rendered = {
        "types.py": "# types\n",
        "resources.py": "# resources\n",
        "profiles.py": "# profiles\n",
    }
    _patch_codegen_pipeline(mod, monkeypatch, tmp_path, rendered)
    out = tmp_path / "out"
    (out / "r4" / "__init__.py").write_text(mod._render_version_init("r4", "R4"), encoding="utf-8")
    for name, content in rendered.items():
        (out / "r4" / name).write_text(content, encoding="utf-8")
    for name, content in mod._render_r4_compat_shims().items():
        (out / name).write_text(content, encoding="utf-8")

    rc = mod.main(["--check"])
    captured = capsys.readouterr()
    assert rc == 0
    assert "up to date" in captured.out
    assert captured.err == ""


def test_codegen_check_drifted_or_missing_returns_one(
    monkeypatch: pytest.MonkeyPatch, tmp_path: Path, capsys: pytest.CaptureFixture[str]
) -> None:
    mod = _load_codegen_module()
    rendered = {
        "types.py": "# types\n",
        "resources.py": "# resources\n",
        "profiles.py": "# profiles\n",
    }
    _patch_codegen_pipeline(mod, monkeypatch, tmp_path, rendered)
    out = tmp_path / "out"
    (out / "r4" / "__init__.py").write_text(mod._render_version_init("r4", "R4"), encoding="utf-8")
    (out / "r4" / "types.py").write_text("# stale\n", encoding="utf-8")
    (out / "r4" / "resources.py").write_text("# resources\n", encoding="utf-8")
    # r4/profiles.py intentionally missing
    for name, content in mod._render_r4_compat_shims().items():
        (out / name).write_text(content, encoding="utf-8")

    rc = mod.main(["--check"])
    captured = capsys.readouterr()
    assert rc == 1
    assert "r4/types.py" in captured.err
    assert "r4/profiles.py" in captured.err
    assert "r4/resources.py" not in captured.err


def test_codegen_missing_r4_pkg_returns_one(
    monkeypatch: pytest.MonkeyPatch, tmp_path: Path, capsys: pytest.CaptureFixture[str]
) -> None:
    mod = _load_codegen_module()
    missing_pkg = tmp_path / "does_not_exist"
    monkeypatch.setattr(mod, "R4_PKG", missing_pkg)

    rc = mod.main(["--check"])
    captured = capsys.readouterr()
    assert rc == 1
    assert "not found" in captured.err


def test_fhir_base_model_has_no_before_model_validator() -> None:
    base_path = Path(__file__).resolve().parents[1] / "src" / "fhirlance" / "base.py"
    tree = ast.parse(base_path.read_text(encoding="utf-8"), filename=str(base_path))

    fhir_base_cls = next(
        (
            node
            for node in tree.body
            if isinstance(node, ast.ClassDef) and node.name == "FHIRBaseModel"
        ),
        None,
    )
    assert fhir_base_cls is not None

    def _is_before_model_validator(dec: ast.expr) -> bool:
        if not isinstance(dec, ast.Call):
            return False
        func_name = (
            dec.func.id
            if isinstance(dec.func, ast.Name)
            else dec.func.attr
            if isinstance(dec.func, ast.Attribute)
            else None
        )
        if func_name != "model_validator":
            return False
        if dec.args and isinstance(dec.args[0], ast.Constant) and dec.args[0].value == "before":
            return True
        return any(
            kw.arg == "mode" and isinstance(kw.value, ast.Constant) and kw.value.value == "before"
            for kw in dec.keywords
        )

    assert not any(_is_before_model_validator(dec) for dec in fhir_base_cls.decorator_list)
    for item in fhir_base_cls.body:
        if isinstance(item, (ast.FunctionDef, ast.AsyncFunctionDef)):
            assert not any(_is_before_model_validator(dec) for dec in item.decorator_list)
