"""Runtime Implementation Guide (IG) loader and StructureDefinition compiler."""

from __future__ import annotations

import json
import re
import tarfile
import threading
from collections.abc import Mapping
from dataclasses import dataclass, field
from pathlib import Path
from typing import TYPE_CHECKING, Any

from fhirlance.conceptmap import ConceptMapRegistry
from fhirlance.extension_spec import extract_extension_spec, resolve_all_extensions
from fhirlance.extensions import (
    _RAW_BUILTIN_EXTENSIONS,
    COMPILED_EXTENSIONS,
    CompiledExtension,
    compile_extensions,
)
from fhirlance.pkg_manager import (
    find_package_dir,
    read_package_fhir_versions,
    resolve_transitive_packages,
)
from fhirlance.profile_engine import COMPILED_PROFILES, CompiledProfile, compile_profiles
from fhirlance.profiles import PROFILE_CONSTRAINTS
from fhirlance.resources import RESOURCE_MODELS
from fhirlance.slicing_spec import extract_slice_groups, merge_slice_groups
from fhirlance.versions import (
    DEFAULT_FHIR_VERSION,
    FhirVersion,
    FhirVersionBundle,
    get_base_compiled_extensions,
    get_base_compiled_profiles,
    get_compiled_extensions,
    get_compiled_profiles,
    get_version_bundle,
    normalize_fhir_version,
    reset_compiled_version_caches,
    try_normalize_fhir_version,
)
from fhirlance.vs_expansion import (
    CodeSystemHierarchy,
    expand_value_set_codes,
    merge_code_system_supplements,
)

if TYPE_CHECKING:
    from collections.abc import Sequence

__all__ = [
    "clear_ig_cache",
    "detect_ig_fhir_version",
    "load_compiled_ig_bundle",
    "load_compiled_ig_extensions",
    "load_compiled_ig_profiles",
    "load_ig_concept_maps",
    "load_raw_ig_extensions",
    "load_raw_ig_profiles",
    "register_ig",
    "resolve_effective_fhir_version",
]

_CHOICE_SUFFIX = "[x]"
_CHOICE_SUFFIX_LEN = len(_CHOICE_SUFFIX)
_MAX_FHIR_STRING_LENGTH = 1_048_576
_MAX_SNAPSHOT_TYPE_NARROWING = 4
_MAX_TAR_MEMBER_BYTES = 25 * 1024 * 1024  # 25 MB
_MAX_TAR_MEMBERS = 5000

_VsData = tuple[dict[str, list[str]], dict[str, dict[str, Any]]] | dict[str, list[str]]


def _unpack_vs_data(vs_data: _VsData) -> tuple[dict[str, list[str]], dict[str, dict[str, Any]]]:
    if isinstance(vs_data, tuple):
        return vs_data
    return vs_data, {}


@dataclass
class _IGResources:
    code_systems: list[dict[str, Any]] = field(default_factory=list)
    value_sets: list[dict[str, Any]] = field(default_factory=list)
    structure_definitions: list[dict[str, Any]] = field(default_factory=list)
    concept_maps: list[dict[str, Any]] = field(default_factory=list)


@dataclass
class _ProfileAccumulator:
    required: list[str] = field(default_factory=list)
    forbidden: list[str] = field(default_factory=list)
    max_one: list[str] = field(default_factory=list)
    must_support: list[str] = field(default_factory=list)
    fixed: dict[str, Any] = field(default_factory=dict)
    pattern: dict[str, Any] = field(default_factory=dict)
    max_length: dict[str, int] = field(default_factory=dict)
    min_values: dict[str, Any] = field(default_factory=dict)
    max_values: dict[str, Any] = field(default_factory=dict)
    type_narrowing: dict[str, list[str]] = field(default_factory=dict)
    element_profiles: dict[str, list[str]] = field(default_factory=dict)
    target_types: dict[str, list[str]] = field(default_factory=dict)
    target_profiles: dict[str, list[str]] = field(default_factory=dict)
    target_aggregations: dict[str, list[str]] = field(default_factory=dict)
    bindings: dict[str, list[str]] = field(default_factory=dict)
    binding_specs: dict[str, dict[str, Any]] = field(default_factory=dict)
    preferred_bindings: dict[str, str | dict[str, Any]] = field(default_factory=dict)
    slices: dict[str, dict[str, Any]] = field(default_factory=dict)
    bundle: FhirVersionBundle = field(default_factory=lambda: get_version_bundle("r4"))


def _collect_concepts(concepts: Sequence[Any], out: list[str]) -> None:
    for concept in concepts:
        if not isinstance(concept, dict):
            continue
        code = concept.get("code")
        if code:
            out.append(code)
        sub_concepts = concept.get("concept") or []
        if isinstance(sub_concepts, list):
            _collect_concepts(sub_concepts, out)


def _collect_expansion_codes(contains: Sequence[Any], out: list[str]) -> None:
    for item in contains:
        if not isinstance(item, dict):
            continue
        code = item.get("code")
        if code:
            out.append(code)
        sub_contains = item.get("contains") or []
        if isinstance(sub_contains, list):
            _collect_expansion_codes(sub_contains, out)


_BUILTIN_CS_HIERARCHIES_BY_VERSION: dict[FhirVersion, dict[str, CodeSystemHierarchy]] = {}


def _extract_code_systems(cs_list: list[dict[str, Any]]) -> dict[str, list[str]]:
    code_systems: dict[str, list[str]] = {}
    for cs in cs_list:
        url = cs.get("url")
        if not isinstance(url, str) or not url:
            continue
        codes: list[str] = []
        concepts = cs.get("concept") or []
        _collect_concepts(concepts, codes)
        if codes:
            base_url, _, embedded_ver = url.partition("|")
            raw_ver = cs.get("version")
            ver = raw_ver if isinstance(raw_ver, str) and raw_ver else embedded_ver
            code_systems[base_url] = codes
            if ver:
                code_systems[f"{base_url}|{ver}"] = codes
    return code_systems


def _builtin_cs_hierarchies(version: FhirVersion) -> dict[str, CodeSystemHierarchy]:
    with _CACHE_LOCK:
        cached = _BUILTIN_CS_HIERARCHIES_BY_VERSION.get(version)
        if cached is not None:
            return cached
    bundle = get_version_bundle(version)
    built = {
        url: CodeSystemHierarchy(
            codes=codes,
            descendants={},
            children={},
            ancestors={},
            property_values={},
        )
        for url, codes in bundle.frozen_complete_code_systems.items()
    }
    with _CACHE_LOCK:
        return _BUILTIN_CS_HIERARCHIES_BY_VERSION.setdefault(version, built)


def _build_hierarchies_from_codes(
    code_systems: Mapping[str, Sequence[str]],
    *,
    fhir_version: FhirVersion = "r4",
) -> dict[str, CodeSystemHierarchy]:
    hierarchies = dict(_builtin_cs_hierarchies(fhir_version))
    for url, codes in code_systems.items():
        if url not in hierarchies:
            hierarchies[url] = CodeSystemHierarchy(
                codes=frozenset(codes),
                descendants={},
                children={},
                ancestors={},
                property_values={},
            )
    return hierarchies


def _collect_explicit_include_codes(
    vs: dict[str, Any],
    all_codes: frozenset[str],
) -> tuple[dict[str, set[str]], dict[str, str]]:
    explicit_by_sys: dict[str, set[str]] = {}
    sys_versions: dict[str, str] = {}
    compose = vs.get("compose")
    if isinstance(compose, dict):
        for inc in compose.get("include") or []:
            if not isinstance(inc, dict):
                continue
            raw_sys = inc.get("system")
            if not isinstance(raw_sys, str) or not raw_sys:
                continue
            sys_url, _, embedded_ver = raw_sys.partition("|")
            inc_ver = inc.get("version")
            effective_ver = inc_ver if isinstance(inc_ver, str) and inc_ver else embedded_ver
            if effective_ver:
                sys_versions[sys_url] = effective_ver
            concepts = inc.get("concept")
            if isinstance(concepts, list):
                c_codes = {
                    c["code"]
                    for c in concepts
                    if isinstance(c, dict) and isinstance(c.get("code"), str) and c["code"]
                }
                kept = c_codes & all_codes
                if kept:
                    explicit_by_sys.setdefault(sys_url, set()).update(kept)
    return explicit_by_sys, sys_versions


def _build_vs_spec(
    vs: dict[str, Any],
    all_codes: frozenset[str],
    systems: frozenset[str],
    hierarchies: Mapping[str, CodeSystemHierarchy],
) -> dict[str, Any]:
    explicit_by_sys, sys_versions = _collect_explicit_include_codes(vs, all_codes)
    system_codes: dict[str, list[str]] = {
        s: sorted(codes) for s, codes in explicit_by_sys.items() if codes
    }
    external_systems: list[str] = []

    for sys_url in sorted(systems):
        ver = sys_versions.get(sys_url, "")
        cs_hier = hierarchies.get(f"{sys_url}|{ver}") if ver else None
        if cs_hier is None:
            cs_hier = hierarchies.get(sys_url)
        if cs_hier is not None:
            matched = all_codes & cs_hier.codes
            if matched:
                merged = set(system_codes.get(sys_url, ())) | matched
                system_codes[sys_url] = sorted(merged)
        elif sys_url not in system_codes:
            external_systems.append(sys_url)

    return {
        "codes": sorted(all_codes),
        "system_codes": system_codes,
        "external_systems": sorted(set(external_systems)),
    }


def _vs_index_keys(vs: dict[str, Any]) -> list[str]:
    raw_url = vs.get("url")
    if not isinstance(raw_url, str) or not raw_url:
        return []
    base_url, _, embedded_ver = raw_url.partition("|")
    raw_ver = vs.get("version")
    ver = raw_ver if isinstance(raw_ver, str) and raw_ver else embedded_ver
    keys = [base_url]
    if ver:
        keys.append(f"{base_url}|{ver}")
    return keys


def _extract_value_sets(
    vs_list: list[dict[str, Any]],
    code_systems: dict[str, list[str]],
    vs_specs: dict[str, dict[str, Any]] | None = None,
    *,
    hierarchies: Mapping[str, CodeSystemHierarchy] | None = None,
) -> dict[str, list[str]]:
    eff_hierarchies = (
        hierarchies if hierarchies is not None else _build_hierarchies_from_codes(code_systems)
    )
    value_sets: dict[str, list[str]] = {}
    resolved_vs: dict[str, frozenset[str]] = {}
    incomplete_indices: list[int] = []

    for idx, vs in enumerate(vs_list):
        keys = _vs_index_keys(vs)
        if not keys:
            continue
        all_codes, systems, complete = expand_value_set_codes(vs, eff_hierarchies, resolved_vs)
        if not complete:
            incomplete_indices.append(idx)
        for key in keys:
            if all_codes:
                resolved_vs[key] = all_codes
        spec = _build_vs_spec(vs, all_codes, systems, eff_hierarchies)
        _store_vs_entry(keys, spec, value_sets, vs_specs)

    for idx in incomplete_indices:
        vs = vs_list[idx]
        keys = _vs_index_keys(vs)
        all_codes, systems, _ = expand_value_set_codes(vs, eff_hierarchies, resolved_vs)
        for key in keys:
            if all_codes:
                resolved_vs[key] = all_codes
        spec = _build_vs_spec(vs, all_codes, systems, eff_hierarchies)
        _store_vs_entry(keys, spec, value_sets, vs_specs)

    return value_sets


def _store_vs_entry(
    keys: list[str],
    spec: dict[str, Any],
    value_sets: dict[str, list[str]],
    vs_specs: dict[str, dict[str, Any]] | None,
) -> None:
    codes: list[str] = spec["codes"]
    if codes:
        for key in keys:
            value_sets[key] = codes
            if vs_specs is not None:
                vs_specs[key] = spec
    elif vs_specs is not None and (spec["system_codes"] or spec["external_systems"]):
        for key in keys:
            vs_specs[key] = spec


def _extract_fixed_or_pattern(el: dict[str, Any] | None) -> tuple[Any | None, Any | None]:
    if not el:
        return None, None
    fixed = next((v for k, v in el.items() if k.startswith("fixed")), None)
    pattern = next((v for k, v in el.items() if k.startswith("pattern")), None)
    return fixed, pattern


def _resolve_target_profile(
    tp: str,
    sd_type_by_url: dict[str, str],
    bundle: FhirVersionBundle | None = None,
) -> str:
    url = tp.split("|", maxsplit=1)[0]
    if url in sd_type_by_url:
        return sd_type_by_url[url]
    effective_bundle = bundle if bundle is not None else get_version_bundle("r4")
    prof_constraints = effective_bundle.profile_constraints
    res_models = effective_bundle.resource_models
    sorted_models = effective_bundle.sorted_resource_names
    if url in prof_constraints and prof_constraints[url].get("base_type"):
        return str(prof_constraints[url]["base_type"])

    slug = url.rstrip("/").rsplit("/", 1)[-1]
    if slug in res_models:
        return slug

    # Match case-insensitively or as a token in the slug (longest match first)
    slug_tokens = [tok.lower() for tok in re.split(r"[-_.]", slug) if tok]
    slug_lower = slug.lower()
    for rtype in sorted_models:
        rt_lower = rtype.lower()
        if rt_lower == slug_lower or rt_lower in slug_tokens:
            return rtype

    for rtype in sorted_models:
        if rtype.lower() in slug_lower:
            return rtype

    return ""


def _record_slice_element(
    el: dict[str, Any],
    slices: dict[str, dict[str, Any]],
) -> None:
    el_id = el.get("id", "")
    parts = el_id.split(".")
    slice_seg_idx = next((i for i, seg in enumerate(parts) if ":" in seg), None)
    if slice_seg_idx is None:
        return

    slice_root_id = ".".join(parts[: slice_seg_idx + 1])
    slice_parent_path = ".".join(seg.split(":")[0] for seg in parts[: slice_seg_idx + 1])
    entry = slices.setdefault(
        slice_root_id,
        {"path": slice_parent_path, "min": 0, "max": None, "matchers": {}},
    )
    fixed, pattern = _extract_fixed_or_pattern(el)
    rel_sub = (
        ""
        if el_id == slice_root_id
        else ".".join(seg.split(":")[0] for seg in parts[slice_seg_idx + 1 :])
    )
    if el_id == slice_root_id:
        if el.get("min", 0) >= 1:
            entry["min"] = el["min"]
        if el.get("max") is not None:
            entry["max"] = el["max"]
    if fixed is not None:
        entry["matchers"][rel_sub] = ("fixed", fixed)
    if pattern is not None:
        entry["matchers"][rel_sub] = ("pattern", pattern)


def _record_reference_type(
    type_entry: dict[str, Any],
    path: str,
    sd_type_by_url: dict[str, str],
    acc: _ProfileAccumulator,
) -> None:
    targets = type_entry.get("targetProfile") or []
    allowed = sorted(
        {
            resolved
            for tp in targets
            if (resolved := _resolve_target_profile(tp, sd_type_by_url, acc.bundle))
        }
    )
    if allowed:
        acc.target_types[path] = allowed
    profiles = sorted(
        {
            cleaned
            for tp in targets
            if isinstance(tp, str) and (cleaned := tp.split("|", 1)[0].strip())
        }
    )
    if profiles:
        acc.target_profiles[path] = profiles
    raw_aggs = type_entry.get("aggregation") or []
    aggs = sorted({a.strip() for a in raw_aggs if isinstance(a, str) and a.strip()})
    if aggs:
        acc.target_aggregations[path] = aggs


def _record_type_profile(
    type_entry: dict[str, Any],
    path: str,
    acc: _ProfileAccumulator,
) -> None:
    raw_profiles = type_entry.get("profile")
    if not isinstance(raw_profiles, list) or not raw_profiles:
        return
    cleaned = sorted(
        {
            p.split("|", 1)[0].strip()
            for p in raw_profiles
            if isinstance(p, str) and p.split("|", 1)[0].strip()
        }
    )
    if not cleaned:
        return
    if path.endswith(_CHOICE_SUFFIX):
        t_code = type_entry.get("code")
        if not isinstance(t_code, str) or not t_code:
            return
        target_path = f"{path[:-_CHOICE_SUFFIX_LEN]}{t_code[0].upper()}{t_code[1:]}"
    else:
        target_path = path
    existing = acc.element_profiles.get(target_path, [])
    acc.element_profiles[target_path] = sorted(set(existing) | set(cleaned))


def _record_element_types(
    el: dict[str, Any],
    path: str,
    sd_type_by_url: dict[str, str],
    acc: _ProfileAccumulator,
) -> None:
    el_types = el.get("type") or []
    if path.endswith(_CHOICE_SUFFIX) and el_types:
        acc.type_narrowing[path] = [
            t["code"] for t in el_types if isinstance(t, dict) and t.get("code")
        ]
    for type_entry in el_types:
        if not isinstance(type_entry, dict):
            continue
        t_code = type_entry.get("code")
        if t_code == "Reference":
            _record_reference_type(type_entry, path, sd_type_by_url, acc)
        if t_code != "Extension":
            _record_type_profile(type_entry, path, acc)


def _record_element_binding(
    el: dict[str, Any],
    path: str,
    value_sets: dict[str, list[str]],
    vs_specs: dict[str, dict[str, Any]],
    acc: _ProfileAccumulator,
) -> None:
    binding = el.get("binding") or {}
    strength = binding.get("strength")
    raw_vs = binding.get("valueSet")
    if not isinstance(raw_vs, str) or not raw_vs:
        return
    vs_url = raw_vs.split("|", maxsplit=1)[0]
    rel_path = path.split(".", 1)[1] if "." in path else path
    builtin_vs = acc.bundle.value_set_specs
    spec_entry = (
        vs_specs.get(raw_vs)
        or vs_specs.get(vs_url)
        or builtin_vs.get(raw_vs)
        or builtin_vs.get(vs_url)
    )
    if strength in ("required", "extensible"):
        acc.binding_specs[rel_path] = {
            "strength": strength,
            "value_set": raw_vs,
            "vs_spec": spec_entry,
        }
        vs_codes = value_sets.get(raw_vs) or value_sets.get(vs_url)
        if strength == "required" and vs_codes is not None:
            acc.bindings[path] = vs_codes
    elif strength == "preferred":
        acc.preferred_bindings[rel_path] = (
            {"value_set": raw_vs, "vs_spec": spec_entry} if spec_entry else raw_vs
        )


def _record_value_bounds(
    el: dict[str, Any],
    path: str,
    acc: _ProfileAccumulator,
) -> None:
    max_len = el.get("maxLength")
    if (
        isinstance(max_len, int)
        and not isinstance(max_len, bool)
        and max_len > 0
        and max_len != _MAX_FHIR_STRING_LENGTH
    ):
        acc.max_length[path] = max_len
    for k, v in el.items():
        if v is None:
            continue
        if k.startswith("minValue") and len(k) > len("minValue"):
            acc.min_values[path] = v
        elif k.startswith("maxValue") and len(k) > len("maxValue"):
            acc.max_values[path] = v


def _record_differential_element(
    el: dict[str, Any],
    sd_type_by_url: dict[str, str],
    vs_data: _VsData,
    acc: _ProfileAccumulator,
) -> None:
    path = el.get("path", "")
    if "." not in path:
        return
    if ":" in el.get("id", ""):
        _record_slice_element(el, acc.slices)
        return

    if el.get("min", 0) >= 1:
        acc.required.append(path)
    is_forbidden = el.get("max") == "0"
    if is_forbidden:
        acc.forbidden.append(path)
    elif el.get("max") == "1":
        acc.max_one.append(path)
    if el.get("mustSupport") is True and not is_forbidden:
        acc.must_support.append(path)

    fixed, pattern = _extract_fixed_or_pattern(el)
    if fixed is not None:
        acc.fixed[path] = fixed
    if pattern is not None:
        acc.pattern[path] = pattern

    _record_value_bounds(el, path, acc)
    _record_element_types(el, path, sd_type_by_url, acc)
    value_sets, vs_specs = _unpack_vs_data(vs_data)
    _record_element_binding(el, path, value_sets, vs_specs, acc)


def _record_snapshot_element(
    el: dict[str, Any],
    base_elements: dict[str, dict[str, Any]],
    sd_type_by_url: dict[str, str],
    vs_data: _VsData,
    acc: _ProfileAccumulator,
) -> None:
    path = el.get("path", "")
    if "." not in path:
        return
    if ":" in el.get("id", ""):
        _record_slice_element(el, acc.slices)
        return

    base_el = base_elements.get(path)
    base_min = base_el.get("min", 0) if base_el else 0
    base_max = base_el.get("max") if base_el else None

    if el.get("min", 0) >= 1 and base_min == 0:
        acc.required.append(path)
    is_forbidden = el.get("max") == "0"
    if is_forbidden and base_max != "0":
        acc.forbidden.append(path)
    elif el.get("max") == "1" and base_max == "*":
        acc.max_one.append(path)
    if el.get("mustSupport") is True and not is_forbidden:
        acc.must_support.append(path)

    fixed, pattern = _extract_fixed_or_pattern(el)
    b_fixed, b_pattern = _extract_fixed_or_pattern(base_el)
    if fixed is not None and fixed != b_fixed:
        acc.fixed[path] = fixed
    if pattern is not None and pattern != b_pattern:
        acc.pattern[path] = pattern

    _record_value_bounds(el, path, acc)
    _record_element_types(el, path, sd_type_by_url, acc)
    value_sets, vs_specs = _unpack_vs_data(vs_data)
    _record_element_binding(el, path, value_sets, vs_specs, acc)


def _get_base_elements(
    raw_base_def: str | None,
    base_type: str | None,
    all_sds: dict[str, dict[str, Any]],
    bundle: FhirVersionBundle | None = None,
) -> dict[str, dict[str, Any]]:
    base_def = raw_base_def.split("|", 1)[0] if isinstance(raw_base_def, str) else None
    if base_def and base_def in all_sds:
        snapshot = all_sds[base_def].get("snapshot") or {}
        return {
            el["path"]: el
            for el in (snapshot.get("element") or [])
            if isinstance(el, dict) and "path" in el
        }
    res_models = bundle.resource_models if bundle is not None else RESOURCE_MODELS
    base_map: dict[str, dict[str, Any]] = {}
    if base_type and base_type in res_models:
        model = res_models[base_type]
        for field_name, field_info in model.model_fields.items():
            if field_name.startswith("_"):
                continue
            is_req = field_info.is_required()
            is_list = "list" in str(field_info.annotation)
            base_map[f"{base_type}.{field_name}"] = {
                "min": 1 if is_req else 0,
                "max": "*" if is_list else "1",
            }
    return base_map


def _extract_constraints(elements: Sequence[Any]) -> list[dict[str, str]]:
    constraints: list[dict[str, str]] = []
    seen: set[tuple[str, str]] = set()
    for el in elements:
        if not isinstance(el, dict):
            continue
        path = el.get("path", "")
        if not path:
            continue
        for c in el.get("constraint") or ():
            if not isinstance(c, dict):
                continue
            key = str(c.get("key") or "")
            severity = str(c.get("severity") or "")
            expression = str(c.get("expression") or "").strip()
            if not key or key == "ele-1" or not expression or severity not in ("error", "warning"):
                continue
            if (path, key) in seen:
                continue
            seen.add((path, key))
            constraints.append(
                {
                    "key": key,
                    "severity": severity,
                    "human": str(c.get("human") or ""),
                    "expression": expression,
                    "path": path,
                }
            )
    return constraints


def _merge_constraints(
    parent_constraints: list[dict[str, str]],
    child_constraints: list[dict[str, str]],
) -> list[dict[str, str]]:
    merged: dict[tuple[str, str], dict[str, str]] = {
        (c["path"], c["key"]): c for c in parent_constraints
    }
    for c in child_constraints:
        merged[(c["path"], c["key"])] = c
    return list(merged.values())


def _extract_profile_spec(
    sd: dict[str, Any],
    sd_type_by_url: dict[str, str],
    vs_data: _VsData,
    all_sds: dict[str, dict[str, Any]],
    *,
    bundle: FhirVersionBundle | None = None,
) -> dict[str, Any]:
    effective_bundle = bundle if bundle is not None else get_version_bundle("r4")
    acc = _ProfileAccumulator(bundle=effective_bundle)
    diff = sd.get("differential") or {}
    diff_elements = diff.get("element") or []
    if diff_elements:
        for el in diff_elements:
            if isinstance(el, dict):
                _record_differential_element(el, sd_type_by_url, vs_data, acc)
    else:
        base_elements = _get_base_elements(
            sd.get("baseDefinition"), sd.get("type"), all_sds, effective_bundle
        )
        snap = sd.get("snapshot") or {}
        for el in snap.get("element") or []:
            if isinstance(el, dict):
                _record_snapshot_element(el, base_elements, sd_type_by_url, vs_data, acc)

    snap = sd.get("snapshot") or {}
    for el in snap.get("element") or []:
        if not isinstance(el, dict):
            continue
        sp = el.get("path", "")
        if sp.endswith(_CHOICE_SUFFIX) and ":" not in el.get("id", ""):
            el_types = el.get("type") or []
            stypes = [t["code"] for t in el_types if isinstance(t, dict) and t.get("code")]
            if stypes and len(stypes) <= _MAX_SNAPSHOT_TYPE_NARROWING:
                acc.type_narrowing.setdefault(sp, stypes)

    forbidden = sorted(set(acc.forbidden))
    return {
        "base_type": sd.get("type"),
        "base_definition": sd.get("baseDefinition"),
        "required": sorted(set(acc.required)),
        "forbidden": forbidden,
        "max_one": sorted(set(acc.max_one)),
        "must_support": sorted(set(acc.must_support) - set(forbidden)),
        "fixed": acc.fixed,
        "pattern": acc.pattern,
        "max_length": acc.max_length,
        "min_values": acc.min_values,
        "max_values": acc.max_values,
        "type_narrowing": acc.type_narrowing,
        "element_profiles": acc.element_profiles,
        "target_types": acc.target_types,
        "target_profiles": acc.target_profiles,
        "target_aggregations": acc.target_aggregations,
        "bindings": acc.bindings,
        "binding_specs": acc.binding_specs,
        "preferred_bindings": acc.preferred_bindings,
        "constraints": _extract_constraints(
            diff_elements if diff_elements else (snap.get("element") or []),
        ),
        "slices": [s for s in acc.slices.values() if s["min"] >= 1 and s["matchers"]],
        "slice_groups": extract_slice_groups(
            diff_elements if diff_elements else (snap.get("element") or []),
        ),
    }


def _merge_max_length(
    parent_ml: dict[str, int],
    child_ml: dict[str, int],
) -> dict[str, int]:
    merged = dict(parent_ml)
    for path, val in child_ml.items():
        merged[path] = min(merged[path], val) if path in merged else val
    return merged


def _unwrap_bound_comparable(val: Any) -> int | float | str | None:
    if isinstance(val, dict):
        val = val.get("value")
    if isinstance(val, bool):
        return None
    if isinstance(val, (int, float, str)):
        return val
    return None


def _pick_tighter_bound(prev: Any, val: Any, *, take_max: bool) -> Any:
    comp_prev = _unwrap_bound_comparable(prev)
    comp_val = _unwrap_bound_comparable(val)
    if isinstance(comp_prev, (int, float)) and isinstance(comp_val, (int, float)):
        return val if (comp_val > comp_prev if take_max else comp_val < comp_prev) else prev
    if isinstance(comp_prev, str) and isinstance(comp_val, str):
        return val if (comp_val > comp_prev if take_max else comp_val < comp_prev) else prev
    return val


def _merge_bound_values(
    parent_vals: dict[str, Any],
    child_vals: dict[str, Any],
    *,
    take_max: bool,
) -> dict[str, Any]:
    merged = dict(parent_vals)
    for path, val in child_vals.items():
        merged[path] = (
            _pick_tighter_bound(merged[path], val, take_max=take_max) if path in merged else val
        )
    return merged


def _merge_profile_with_parent(
    spec: dict[str, Any],
    parent: dict[str, Any] | None,
) -> dict[str, Any]:
    p_req = set(parent["required"]) if parent and "required" in parent else set()
    p_forb = set(parent["forbidden"]) if parent and "forbidden" in parent else set()
    p_max1 = set(parent["max_one"]) if parent and "max_one" in parent else set()
    p_ms = set(parent.get("must_support", [])) if parent else set()
    merged_forb = p_forb | set(spec.get("forbidden", []))

    p_fixed = parent.get("fixed", {}) if parent else {}
    p_pat = parent.get("pattern", {}) if parent else {}
    p_narr = parent.get("type_narrowing", {}) if parent else {}
    p_ep = parent.get("element_profiles", {}) if parent else {}
    p_tgt = parent.get("target_types", {}) if parent else {}
    p_tp = parent.get("target_profiles", {}) if parent else {}
    p_ta = parent.get("target_aggregations", {}) if parent else {}
    p_bind = parent.get("bindings", {}) if parent else {}
    p_sl = parent.get("slices", []) if parent else []
    p_bs = parent.get("binding_specs", {}) if parent else {}

    merged_bs = {**p_bs, **spec.get("binding_specs", {})}
    for path, p_spec in p_bs.items():
        if p_spec.get("strength") == "required" and path in merged_bs:
            merged_bs[path] = {**merged_bs[path], "strength": "required"}

    return {
        "base_type": spec.get("base_type") or (parent.get("base_type") if parent else None),
        "base_definition": spec.get("base_definition"),
        "required": sorted(p_req | set(spec.get("required", []))),
        "forbidden": sorted(merged_forb),
        "max_one": sorted(p_max1 | set(spec.get("max_one", []))),
        "must_support": sorted((p_ms | set(spec.get("must_support", []))) - merged_forb),
        "fixed": {**p_fixed, **spec.get("fixed", {})},
        "pattern": {**p_pat, **spec.get("pattern", {})},
        "max_length": _merge_max_length(
            parent.get("max_length", {}) if parent else {},
            spec.get("max_length", {}),
        ),
        "min_values": _merge_bound_values(
            parent.get("min_values", {}) if parent else {},
            spec.get("min_values", {}),
            take_max=True,
        ),
        "max_values": _merge_bound_values(
            parent.get("max_values", {}) if parent else {},
            spec.get("max_values", {}),
            take_max=False,
        ),
        "type_narrowing": {**p_narr, **spec.get("type_narrowing", {})},
        "element_profiles": {**p_ep, **spec.get("element_profiles", {})},
        "target_types": {**p_tgt, **spec.get("target_types", {})},
        "target_profiles": {**p_tp, **spec.get("target_profiles", {})},
        "target_aggregations": {**p_ta, **spec.get("target_aggregations", {})},
        "bindings": {**p_bind, **spec.get("bindings", {})},
        "binding_specs": merged_bs,
        "preferred_bindings": {
            **(parent.get("preferred_bindings", {}) if parent else {}),
            **spec.get("preferred_bindings", {}),
        },
        "constraints": _merge_constraints(
            parent.get("constraints", []) if parent else [],
            spec.get("constraints", []),
        ),
        "slices": [*p_sl, *spec.get("slices", [])],
        "slice_groups": merge_slice_groups(
            parent.get("slice_groups", []) if parent else [],
            spec.get("slice_groups", []),
        ),
    }


def _resolve_profile(
    url: str,
    profiles: dict[str, dict[str, Any]],
    resolved: dict[str, dict[str, Any]],
    seen: set[str],
    *,
    builtin_profiles: Mapping[str, dict[str, Any]] = PROFILE_CONSTRAINTS,
) -> dict[str, Any] | None:
    if url in resolved:
        return resolved[url]
    if url in seen:
        return None
    spec = profiles.get(url)
    if spec is None:
        clean_url = url.split("|", 1)[0]
        if clean_url in builtin_profiles:
            return builtin_profiles[clean_url]
        return None

    seen.add(url)
    raw_parent = spec.get("base_definition")
    parent_url = raw_parent.split("|", 1)[0] if isinstance(raw_parent, str) else None
    parent: dict[str, Any] | None = None
    if parent_url:
        if parent_url in profiles:
            parent = _resolve_profile(
                parent_url,
                profiles,
                resolved,
                seen,
                builtin_profiles=builtin_profiles,
            )
        elif parent_url in builtin_profiles:
            parent = builtin_profiles[parent_url]

    merged = _merge_profile_with_parent(spec, parent)
    resolved[url] = merged
    return merged


def _resolve_all_profiles(
    profiles: dict[str, dict[str, Any]],
    *,
    builtin_profiles: Mapping[str, dict[str, Any]] = PROFILE_CONSTRAINTS,
) -> dict[str, dict[str, Any]]:
    resolved: dict[str, dict[str, Any]] = {}
    for url in profiles:
        _resolve_profile(url, profiles, resolved, set(), builtin_profiles=builtin_profiles)
    return resolved


def _ingest_resource(data: dict[str, Any], container: _IGResources) -> None:
    rt = data.get("resourceType")
    if rt == "Bundle":
        for entry in data.get("entry") or []:
            if isinstance(entry, dict):
                res = entry.get("resource")
                if isinstance(res, dict):
                    _ingest_resource(res, container)
    elif rt == "CodeSystem":
        container.code_systems.append(data)
    elif rt == "ValueSet":
        container.value_sets.append(data)
    elif rt == "StructureDefinition":
        container.structure_definitions.append(data)
    elif rt == "ConceptMap":
        container.concept_maps.append(data)


def _load_from_tarball(path: Path, container: _IGResources) -> None:
    member_count = 0
    with tarfile.open(path, "r:gz") as tar:
        for member in tar:
            member_count += 1
            if member_count > _MAX_TAR_MEMBERS:
                raise ValueError(f"Tarball exceeds maximum member limit of {_MAX_TAR_MEMBERS}")
            norm_name = member.name.replace("\\", "/")
            if norm_name.startswith("/") or ".." in norm_name.split("/"):
                continue
            if not member.isfile() or not norm_name.endswith(".json"):
                continue
            extracted = tar.extractfile(member)
            if extracted is None:
                continue
            raw_bytes = extracted.read(_MAX_TAR_MEMBER_BYTES + 1)
            if len(raw_bytes) > _MAX_TAR_MEMBER_BYTES:
                continue
            try:
                data = json.loads(raw_bytes.decode("utf-8"))
            except (json.JSONDecodeError, UnicodeDecodeError):
                continue
            if isinstance(data, dict):
                _ingest_resource(data, container)


def _load_from_directory(dir_path: Path, container: _IGResources) -> None:
    pkg_dir = dir_path / "package"
    target_dir = pkg_dir if pkg_dir.is_dir() else dir_path
    json_files = list(target_dir.glob("*.json"))
    if not json_files and target_dir != dir_path:
        json_files = list(dir_path.glob("*.json"))

    for jf in json_files:
        try:
            data = json.loads(jf.read_text(encoding="utf-8"))
        except (json.JSONDecodeError, UnicodeDecodeError):
            continue
        if isinstance(data, dict):
            _ingest_resource(data, container)


def _load_from_file(file_path: Path, container: _IGResources) -> None:
    suffixes = file_path.suffixes
    if any(s in (".tgz", ".gz") for s in suffixes):
        _load_from_tarball(file_path, container)
        return

    try:
        data = json.loads(file_path.read_text(encoding="utf-8"))
    except (json.JSONDecodeError, UnicodeDecodeError):
        return
    if isinstance(data, dict):
        _ingest_resource(data, container)


def _load_source(path: Path, container: _IGResources) -> None:
    if path.is_dir():
        _load_from_directory(path, container)
    elif path.is_file():
        _load_from_file(path, container)


def _pkg_sort_key(p: Path) -> tuple[Any, ...]:
    name = p.parent.name if p.name == "package" else p.name
    return tuple(int(part) if part.isdigit() else part for part in re.split(r"(\d+)", name))


def _find_cached_package(source_str: str) -> Path | None:
    cache_dir = Path.home() / ".fhir" / "packages"
    if not cache_dir.is_dir():
        return None

    if "#" in source_str:
        cand_pkg = cache_dir / source_str / "package"
        if cand_pkg.is_dir():
            return cand_pkg
        cand_dir = cache_dir / source_str
        return cand_dir if cand_dir.exists() else None

    matches = sorted(cache_dir.glob(f"{source_str}#*/package"), key=_pkg_sort_key)
    if matches:
        return matches[-1]

    dir_matches = sorted(cache_dir.glob(f"{source_str}#*"), key=_pkg_sort_key)
    if dir_matches:
        cand = dir_matches[-1]
        cand_pkg = cand / "package"
        return cand_pkg if cand_pkg.is_dir() else cand
    return None


def _resolve_source_path(source: str | Path) -> Path:
    local_path = Path(source)
    if local_path.exists():
        return local_path.resolve()

    source_str = str(source)
    cached = _find_cached_package(source_str)
    if cached is not None:
        return cached

    pkg_id, _, pkg_ver = source_str.partition("#")
    pkg_cached = find_package_dir(pkg_id, pkg_ver or None)
    if pkg_cached is not None:
        return pkg_cached

    raise FileNotFoundError(f"IG source not found: {source}")


def _normalize_sources(sources: str | Path | Sequence[str | Path]) -> tuple[str | Path, ...]:
    if isinstance(sources, (str, Path)):
        return (sources,)
    return tuple(sources)


def _resolve_sources_with_deps(sources: str | Path | Sequence[str | Path]) -> list[Path]:
    direct = [_resolve_source_path(s) for s in _normalize_sources(sources)]
    return resolve_transitive_packages(direct)


def _extract_json_fhir_versions(path: Path) -> list[str]:
    try:
        parsed = json.loads(path.read_text(encoding="utf-8"))
    except (OSError, json.JSONDecodeError, UnicodeDecodeError):
        return []
    if not isinstance(parsed, dict):
        return []
    if isinstance(parsed.get("fhirVersion"), str):
        return [parsed["fhirVersion"]]
    if parsed.get("resourceType") == "Bundle":
        versions: list[str] = []
        for entry in parsed.get("entry") or ():
            res = entry.get("resource") if isinstance(entry, dict) else None
            if isinstance(res, dict) and isinstance(res.get("fhirVersion"), str):
                versions.append(res["fhirVersion"])
        return versions
    return []


def _collect_source_fhir_versions(
    path: Path,
    *,
    fp: tuple[str, int, int] | None = None,
) -> set[FhirVersion]:
    """Read declared FHIR versions from a package dir, .tgz, or JSON (fingerprint-cached)."""
    effective_fp = fp if fp is not None else _fingerprint_source(path)
    with _CACHE_LOCK:
        cached = _SOURCE_VERSIONS_CACHE.get(effective_fp)
    if cached is not None:
        detected_cached, raw_cached = cached
        if raw_cached and not detected_cached:
            raise ValueError(
                f"Unsupported FHIR version(s) {list(raw_cached)!r} declared by IG source '{path}'"
            )
        return set(detected_cached)

    raw_versions = read_package_fhir_versions(path)
    if not raw_versions and path.is_file() and path.suffix.lower() == ".json":
        raw_versions = _extract_json_fhir_versions(path)

    detected: set[FhirVersion] = set()
    for raw in raw_versions:
        norm = try_normalize_fhir_version(raw)
        if norm is not None:
            detected.add(norm)

    with _CACHE_LOCK:
        _SOURCE_VERSIONS_CACHE[effective_fp] = (frozenset(detected), tuple(raw_versions))
    if raw_versions and not detected:
        raise ValueError(
            f"Unsupported FHIR version(s) {raw_versions!r} declared by IG source '{path}'"
        )
    return detected


def _pick_preferred_version(versions: set[FhirVersion]) -> FhirVersion:
    for candidate in ("r4", "r4b", "r5"):
        if candidate in versions:
            return candidate
    return DEFAULT_FHIR_VERSION


def detect_ig_fhir_version(
    sources: str | Path | Sequence[str | Path],
) -> FhirVersion | None:
    """Auto-detect the common FHIR version from IG package.json manifests (or SD JSON)."""
    direct_paths = [_resolve_source_path(s) for s in _normalize_sources(sources)]
    declared_sets = [vers for path in direct_paths if (vers := _collect_source_fhir_versions(path))]
    if not declared_sets:
        return None
    common = set.intersection(*declared_sets)
    if not common:
        details = ", ".join(str(sorted(s)) for s in declared_sets)
        raise ValueError(f"Conflicting FHIR versions declared across IG sources: {details}")
    return _pick_preferred_version(common)


def resolve_effective_fhir_version(
    fhir_version: str | None,
    ig_sources: str | Path | Sequence[str | Path] | Mapping[str, Any] | None = None,
) -> FhirVersion:
    """Resolve the effective FHIR version, validating explicit choice against IG manifests."""
    ig_paths = (
        ig_sources
        if ig_sources is not None and not isinstance(ig_sources, Mapping) and ig_sources
        else None
    )
    if fhir_version is not None:
        explicit = normalize_fhir_version(fhir_version)
        if ig_paths is not None:
            for src in _normalize_sources(ig_paths):
                path = _resolve_source_path(src)
                declared = _collect_source_fhir_versions(path)
                if declared and explicit not in declared:
                    raise ValueError(
                        f"FHIR version mismatch: requested {explicit!r} is incompatible "
                        f"with IG source '{src}' (declares {sorted(declared)})"
                    )
        return explicit

    if ig_paths is not None:
        detected = detect_ig_fhir_version(ig_paths)
        if detected is not None:
            return detected
    return DEFAULT_FHIR_VERSION


def load_raw_ig_profiles(
    sources: str | Path | Sequence[str | Path],
    *,
    fhir_version: str | None = None,
) -> dict[str, dict[str, Any]]:
    """Load StructureDefinition profiles from IG sources and resolve inheritance."""
    ver = resolve_effective_fhir_version(fhir_version, sources)
    bundle = get_version_bundle(ver)
    resolved_paths = _resolve_sources_with_deps(sources)
    value_sets, vs_specs, all_sds, sd_type_by_url = _load_ig_sds(resolved_paths, fhir_version=ver)
    raw_profiles: dict[str, dict[str, Any]] = {}
    for url, sd in all_sds.items():
        if (
            sd.get("kind") not in ("resource", "complex-type")
            or sd.get("derivation") != "constraint"
        ):
            continue
        raw_profiles[url] = _extract_profile_spec(
            sd, sd_type_by_url, (value_sets, vs_specs), all_sds, bundle=bundle
        )

    return _resolve_all_profiles(raw_profiles, builtin_profiles=bundle.profile_constraints)


def _fingerprint_source(path: Path) -> tuple[str, int, int]:
    if path.is_file():
        st = path.stat()
        return (str(path), st.st_mtime_ns, st.st_size)
    if path.is_dir():
        pkg = path / "package"
        target_dir = pkg if pkg.is_dir() else path
        json_files = list(target_dir.glob("*.json"))
        if not json_files and target_dir != path:
            json_files = list(path.glob("*.json"))
        if not json_files:
            st = path.stat()
            return (str(path), st.st_mtime_ns, 0)
        max_mtime = 0
        total_size = 0
        for f in json_files:
            st = f.stat()
            max_mtime = max(max_mtime, st.st_mtime_ns)
            total_size += st.st_size
        return (str(path), max_mtime, total_size)
    return (str(path), 0, 0)


_CacheKey = tuple[FhirVersion, tuple[tuple[str, int, int], ...]]
_COMPILED_CACHE: dict[_CacheKey, dict[str, CompiledProfile]] = {}
_COMPILED_EXT_CACHE: dict[_CacheKey, dict[str, CompiledExtension]] = {}
_CONCEPT_MAP_CACHE: dict[tuple[tuple[str, int, int], ...], ConceptMapRegistry] = {}
_SOURCE_VERSIONS_CACHE: dict[
    tuple[str, int, int], tuple[frozenset[FhirVersion], tuple[str, ...]]
] = {}
_CACHE_LOCK = threading.Lock()


def _load_ig_resources(paths: Sequence[Path]) -> _IGResources:
    container = _IGResources()
    for path in reversed(paths):
        _load_source(path, container)
    return container


def _load_ig_sds(
    paths: Sequence[Path],
    *,
    fhir_version: FhirVersion = "r4",
) -> tuple[
    dict[str, list[str]],
    dict[str, dict[str, Any]],
    dict[str, dict[str, Any]],
    dict[str, str],
]:
    container = _load_ig_resources(paths)

    code_systems = _extract_code_systems(container.code_systems)
    hierarchies = _build_hierarchies_from_codes(code_systems, fhir_version=fhir_version)
    hierarchies.update(merge_code_system_supplements(container.code_systems))
    vs_specs: dict[str, dict[str, Any]] = {}
    value_sets = _extract_value_sets(
        container.value_sets, code_systems, vs_specs, hierarchies=hierarchies
    )

    all_sds: dict[str, dict[str, Any]] = {}
    sd_type_by_url: dict[str, str] = {}
    for sd in container.structure_definitions:
        url = sd.get("url")
        if url:
            all_sds[url] = sd
            clean_url = url.split("|", 1)[0]
            all_sds[clean_url] = sd
            sd_type = sd.get("type")
            if sd_type:
                sd_type_by_url[url] = sd_type
                sd_type_by_url[clean_url] = sd_type
    return value_sets, vs_specs, all_sds, sd_type_by_url


def load_raw_ig_extensions(
    sources: Sequence[str | Path],
    *,
    fhir_version: str | None = None,
) -> dict[str, dict[str, Any]]:
    """Load Extension StructureDefinitions from IG sources and resolve inheritance."""
    ver = resolve_effective_fhir_version(fhir_version, sources)
    bundle = get_version_bundle(ver)
    resolved_paths = _resolve_sources_with_deps(sources)
    value_sets, vs_specs, all_sds, sd_type_by_url = _load_ig_sds(resolved_paths, fhir_version=ver)
    raw_exts: dict[str, dict[str, Any]] = {}
    for url, sd in all_sds.items():
        if sd.get("type") == "Extension" and sd.get("derivation") == "constraint":
            raw_exts[url] = extract_extension_spec(sd, sd_type_by_url, value_sets, vs_specs)
    builtin_exts = _RAW_BUILTIN_EXTENSIONS if ver == "r4" else bundle.extension_constraints
    return resolve_all_extensions(raw_exts, dict(builtin_exts))


def _extract_profiles_and_extensions(
    resolved_paths: Sequence[Path],
    *,
    fhir_version: FhirVersion = "r4",
) -> tuple[dict[str, dict[str, Any]], dict[str, dict[str, Any]]]:
    bundle = get_version_bundle(fhir_version)
    value_sets, vs_specs, all_sds, sd_type_by_url = _load_ig_sds(
        resolved_paths, fhir_version=fhir_version
    )
    raw_profiles: dict[str, dict[str, Any]] = {}
    raw_exts: dict[str, dict[str, Any]] = {}
    for url, sd in all_sds.items():
        if sd.get("derivation") != "constraint":
            continue
        if sd.get("type") == "Extension":
            raw_exts[url] = extract_extension_spec(sd, sd_type_by_url, value_sets, vs_specs)
        elif sd.get("kind") in ("resource", "complex-type"):
            raw_profiles[url] = _extract_profile_spec(
                sd, sd_type_by_url, (value_sets, vs_specs), all_sds, bundle=bundle
            )
    builtin_exts = _RAW_BUILTIN_EXTENSIONS if fhir_version == "r4" else bundle.extension_constraints
    return _resolve_all_profiles(
        raw_profiles, builtin_profiles=bundle.profile_constraints
    ), resolve_all_extensions(raw_exts, dict(builtin_exts))


def _resolve_version_from_paths(
    fhir_version: str | None,
    direct_paths: Sequence[Path],
    fingerprints: Mapping[Path, tuple[str, int, int]],
) -> FhirVersion:
    if fhir_version is not None:
        explicit = normalize_fhir_version(fhir_version)
        for path in direct_paths:
            declared = _collect_source_fhir_versions(path, fp=fingerprints.get(path))
            if declared and explicit not in declared:
                raise ValueError(
                    f"FHIR version mismatch: requested {explicit!r} is incompatible "
                    f"with IG source '{path}' (declares {sorted(declared)})"
                )
        return explicit

    declared_sets = [
        vers
        for path in direct_paths
        if (vers := _collect_source_fhir_versions(path, fp=fingerprints.get(path)))
    ]
    if not declared_sets:
        return DEFAULT_FHIR_VERSION
    common = set.intersection(*declared_sets)
    if not common:
        details = ", ".join(str(sorted(s)) for s in declared_sets)
        raise ValueError(f"Conflicting FHIR versions declared across IG sources: {details}")
    return _pick_preferred_version(common)


def load_compiled_ig_bundle_with_version(
    sources: str | Path | Sequence[str | Path],
    *,
    fhir_version: str | None = None,
) -> tuple[FhirVersion, dict[str, CompiledProfile], dict[str, CompiledExtension]]:
    """Load compiled IG profiles/extensions and return the resolved FHIR version in one pass."""
    direct_paths = [_resolve_source_path(s) for s in _normalize_sources(sources)]
    resolved_sources = resolve_transitive_packages(direct_paths)
    fp_map = {p: _fingerprint_source(p) for p in resolved_sources}
    ver = _resolve_version_from_paths(fhir_version, direct_paths, fp_map)
    cache_key: _CacheKey = (ver, tuple(fp_map[p] for p in resolved_sources))
    with _CACHE_LOCK:
        if cache_key in _COMPILED_CACHE and cache_key in _COMPILED_EXT_CACHE:
            return ver, dict(_COMPILED_CACHE[cache_key]), dict(_COMPILED_EXT_CACHE[cache_key])

    bundle = get_version_bundle(ver)
    raw_profiles, raw_exts = _extract_profiles_and_extensions(resolved_sources, fhir_version=ver)
    merged_profiles = get_base_compiled_profiles(ver)
    merged_profiles.update(compile_profiles(raw_profiles, value_set_specs=bundle.value_set_specs))
    merged_exts = get_base_compiled_extensions(ver)
    merged_exts.update(compile_extensions(raw_exts, value_set_specs=bundle.value_set_specs))

    with _CACHE_LOCK:
        _COMPILED_CACHE[cache_key] = merged_profiles
        _COMPILED_EXT_CACHE[cache_key] = merged_exts
    return ver, dict(merged_profiles), dict(merged_exts)


def load_compiled_ig_bundle(
    sources: str | Path | Sequence[str | Path],
    *,
    fhir_version: str | None = None,
) -> tuple[dict[str, CompiledProfile], dict[str, CompiledExtension]]:
    """Load and compile both IG profiles and Extension StructureDefinitions in one pass."""
    _, profiles, exts = load_compiled_ig_bundle_with_version(sources, fhir_version=fhir_version)
    return profiles, exts


def load_compiled_ig_extensions(
    sources: Sequence[str | Path],
    *,
    fhir_version: str | None = None,
) -> dict[str, CompiledExtension]:
    """Load, compile, and merge IG Extension StructureDefinitions with built-ins."""
    _, exts = load_compiled_ig_bundle(sources, fhir_version=fhir_version)
    return exts


def clear_ig_cache() -> None:
    """Clear the compiled IG profiles/extensions cache and reset all version registries."""
    with _CACHE_LOCK:
        _COMPILED_CACHE.clear()
        _COMPILED_EXT_CACHE.clear()
        _CONCEPT_MAP_CACHE.clear()
        _SOURCE_VERSIONS_CACHE.clear()
    reset_compiled_version_caches()


def load_ig_concept_maps(ig_sources: Sequence[str | Path]) -> ConceptMapRegistry:
    """Load ConceptMap resources from IG sources into a cached ConceptMapRegistry."""
    resolved_sources = _resolve_sources_with_deps(ig_sources)
    cache_key = tuple(_fingerprint_source(p) for p in resolved_sources)
    with _CACHE_LOCK:
        cached = _CONCEPT_MAP_CACHE.get(cache_key)
        if cached is not None:
            return cached.copy()

    container = _load_ig_resources(resolved_sources)
    registry = ConceptMapRegistry()
    for cm in container.concept_maps:
        registry.register_dict(cm)

    with _CACHE_LOCK:
        _CONCEPT_MAP_CACHE[cache_key] = registry
    return registry.copy()


def register_ig(
    sources: str | Path | Sequence[str | Path],
    *,
    fhir_version: str | None = None,
) -> dict[str, CompiledProfile]:
    """Compile IG sources and register profiles and extensions globally."""
    ver = resolve_effective_fhir_version(fhir_version, sources)
    compiled, compiled_exts = load_compiled_ig_bundle(_normalize_sources(sources), fhir_version=ver)
    target_profiles = COMPILED_PROFILES if ver == "r4" else get_compiled_profiles(ver)
    target_exts = COMPILED_EXTENSIONS if ver == "r4" else get_compiled_extensions(ver)
    with _CACHE_LOCK:
        target_profiles.update(compiled)
        target_exts.update(compiled_exts)
        return dict(target_profiles)


def load_compiled_ig_profiles(
    sources: str | Path | Sequence[str | Path],
    *,
    fhir_version: str | None = None,
) -> dict[str, CompiledProfile]:
    """Load, compile, and merge IG profiles with built-in compiled profiles."""
    profiles, _ = load_compiled_ig_bundle(_normalize_sources(sources), fhir_version=fhir_version)
    return profiles
