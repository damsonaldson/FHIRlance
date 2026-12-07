"""Lazy multi-version FHIR schema registry (R4, R4B, and R5)."""

from __future__ import annotations

import importlib
import threading
from dataclasses import dataclass
from typing import TYPE_CHECKING, Any, Literal

if TYPE_CHECKING:
    from collections.abc import Mapping

    from fhirlance.base import FHIRBaseModel
    from fhirlance.extensions import CompiledExtension
    from fhirlance.profile_engine import CompiledProfile

FhirVersion = Literal["r4", "r4b", "r5"]

SUPPORTED_FHIR_VERSIONS: tuple[FhirVersion, ...] = ("r4", "r4b", "r5")
DEFAULT_FHIR_VERSION: FhirVersion = "r4"

_VERSION_ALIASES: dict[str, FhirVersion] = {
    "r4": "r4",
    "4.0": "r4",
    "4.0.0": "r4",
    "4.0.1": "r4",
    "r4b": "r4b",
    "4.3": "r4b",
    "4.3.0": "r4b",
    "r5": "r5",
    "5.0": "r5",
    "5.0.0": "r5",
}

_VERSION_METADATA: dict[FhirVersion, tuple[str, str]] = {
    "r4": ("4.0.1", "https://tx.fhir.org/r4"),
    "r4b": ("4.3.0", "https://tx.fhir.org/r4b"),
    "r5": ("5.0.0", "https://tx.fhir.org/r5"),
}


@dataclass(frozen=True, slots=True)
class FhirVersionBundle:
    """Lazy-loaded schema, terminology, and profile bundle for one FHIR release."""

    version: FhirVersion
    fhir_release: str
    default_tx_server: str
    resource_models: Mapping[str, type[FHIRBaseModel]]
    sorted_resource_names: tuple[str, ...]
    complete_code_systems: Mapping[str, list[str]]
    frozen_complete_code_systems: Mapping[str, frozenset[str]]
    value_set_specs: Mapping[str, dict[str, Any]]
    base_resource_bindings: Mapping[str, dict[str, dict[str, str]]]
    complex_type_bindings: Mapping[str, dict[str, dict[str, str]]]
    preferred_resource_bindings: Mapping[str, dict[str, str]]
    base_resource_constraints: Mapping[str, list[dict[str, str]]]
    profile_constraints: Mapping[str, dict[str, Any]]
    extension_constraints: Mapping[str, dict[str, Any]]


_BUNDLE_LOCK = threading.Lock()
_BUNDLES: dict[FhirVersion, FhirVersionBundle] = {}
_BASE_COMPILED_PROFILES: dict[FhirVersion, dict[str, CompiledProfile]] = {}
_BASE_COMPILED_EXTENSIONS: dict[FhirVersion, dict[str, CompiledExtension]] = {}
_COMPILED_PROFILES: dict[FhirVersion, dict[str, CompiledProfile]] = {}
_COMPILED_EXTENSIONS: dict[FhirVersion, dict[str, CompiledExtension]] = {}


_VERSION_PREFIXES: tuple[tuple[str, FhirVersion], ...] = (
    ("4.0.", "r4"),
    ("4.3.", "r4b"),
    ("5.0.", "r5"),
)


def try_normalize_fhir_version(value: str | None) -> FhirVersion | None:
    """Return canonical ``'r4' | 'r4b' | 'r5'`` for a version token, or ``None`` if unrecognized."""
    if value is None:
        return None
    if value in _VERSION_METADATA:
        return value
    cleaned = value.strip().lower()
    if not cleaned:
        return None
    base_ver = cleaned.split("-", 1)[0]
    if base_ver in _VERSION_ALIASES:
        return _VERSION_ALIASES[base_ver]
    for prefix, canonical in _VERSION_PREFIXES:
        if base_ver.startswith(prefix):
            return canonical
    return None


def normalize_fhir_version(value: str | None) -> FhirVersion:
    """Normalize a FHIR version string to ``'r4'``, ``'r4b'``, or ``'r5'``."""
    if value is None:
        return DEFAULT_FHIR_VERSION
    if value in _VERSION_METADATA:
        return value
    normalized = try_normalize_fhir_version(value)
    if normalized is None:
        supported = ", ".join(SUPPORTED_FHIR_VERSIONS)
        raise ValueError(f"Unsupported FHIR version {value!r}; expected one of: {supported}")
    return normalized


def _load_bundle(version: FhirVersion) -> FhirVersionBundle:
    res_mod = importlib.import_module(f"fhirlance.{version}.resources")
    prof_mod = importlib.import_module(f"fhirlance.{version}.profiles")

    resource_models: dict[str, type[FHIRBaseModel]] = res_mod.RESOURCE_MODELS
    complete_cs: dict[str, list[str]] = prof_mod.COMPLETE_CODE_SYSTEMS
    fhir_release, default_tx = _VERSION_METADATA[version]

    return FhirVersionBundle(
        version=version,
        fhir_release=fhir_release,
        default_tx_server=default_tx,
        resource_models=resource_models,
        sorted_resource_names=tuple(sorted(resource_models.keys(), key=len, reverse=True)),
        complete_code_systems=complete_cs,
        frozen_complete_code_systems={k: frozenset(v) for k, v in complete_cs.items()},
        value_set_specs=prof_mod.VALUE_SET_SPECS,
        base_resource_bindings=prof_mod.BASE_RESOURCE_BINDINGS,
        complex_type_bindings=prof_mod.COMPLEX_TYPE_BINDINGS,
        preferred_resource_bindings=prof_mod.PREFERRED_RESOURCE_BINDINGS,
        base_resource_constraints=prof_mod.BASE_RESOURCE_CONSTRAINTS,
        profile_constraints=prof_mod.PROFILE_CONSTRAINTS,
        extension_constraints=prof_mod.EXTENSION_CONSTRAINTS,
    )


def get_version_bundle(version: str | None = None) -> FhirVersionBundle:
    """Return the cached :class:`FhirVersionBundle` for ``version`` (lazy-loaded)."""
    if version in _BUNDLES:
        return _BUNDLES[version]
    ver = normalize_fhir_version(version)
    cached = _BUNDLES.get(ver)
    if cached is not None:
        return cached
    with _BUNDLE_LOCK:
        cached = _BUNDLES.get(ver)
        if cached is None:
            cached = _load_bundle(ver)
            _BUNDLES[ver] = cached
        return cached


def _ensure_compiled_profiles_locked(ver: FhirVersion) -> dict[str, CompiledProfile]:
    cached = _COMPILED_PROFILES.get(ver)
    if cached is not None:
        return cached
    from fhirlance.profile_engine import COMPILED_PROFILES, compile_profiles  # noqa: PLC0415

    if ver == "r4":
        _BASE_COMPILED_PROFILES[ver] = dict(COMPILED_PROFILES)
        _COMPILED_PROFILES[ver] = COMPILED_PROFILES
        return COMPILED_PROFILES
    bundle = _BUNDLES.get(ver) or _load_bundle(ver)
    _BUNDLES[ver] = bundle
    compiled = compile_profiles(
        bundle.profile_constraints,
        value_set_specs=bundle.value_set_specs,
    )
    _BASE_COMPILED_PROFILES[ver] = dict(compiled)
    _COMPILED_PROFILES[ver] = compiled
    return compiled


def _ensure_compiled_extensions_locked(ver: FhirVersion) -> dict[str, CompiledExtension]:
    cached = _COMPILED_EXTENSIONS.get(ver)
    if cached is not None:
        return cached
    from fhirlance.extensions import COMPILED_EXTENSIONS, compile_extensions  # noqa: PLC0415

    if ver == "r4":
        _BASE_COMPILED_EXTENSIONS[ver] = dict(COMPILED_EXTENSIONS)
        _COMPILED_EXTENSIONS[ver] = COMPILED_EXTENSIONS
        return COMPILED_EXTENSIONS
    bundle = _BUNDLES.get(ver) or _load_bundle(ver)
    _BUNDLES[ver] = bundle
    compiled = compile_extensions(
        bundle.extension_constraints,
        value_set_specs=bundle.value_set_specs,
    )
    _BASE_COMPILED_EXTENSIONS[ver] = dict(compiled)
    _COMPILED_EXTENSIONS[ver] = compiled
    return compiled


def get_compiled_profiles(version: str | None = None) -> dict[str, CompiledProfile]:
    """Return active compiled profiles (built-in + registered) for ``version``."""
    if version in _COMPILED_PROFILES:
        return _COMPILED_PROFILES[version]
    ver = normalize_fhir_version(version)
    with _BUNDLE_LOCK:
        return _ensure_compiled_profiles_locked(ver)


def get_base_compiled_profiles(version: str | None = None) -> dict[str, CompiledProfile]:
    """Return a clean copy of built-in compiled profiles (excluding ``register_ig`` overlays)."""
    ver = normalize_fhir_version(version)
    with _BUNDLE_LOCK:
        _ensure_compiled_profiles_locked(ver)
        return dict(_BASE_COMPILED_PROFILES[ver])


def get_compiled_extensions(version: str | None = None) -> dict[str, CompiledExtension]:
    """Return active compiled extensions (built-in + registered) for ``version``."""
    if version in _COMPILED_EXTENSIONS:
        return _COMPILED_EXTENSIONS[version]
    ver = normalize_fhir_version(version)
    with _BUNDLE_LOCK:
        return _ensure_compiled_extensions_locked(ver)


def get_base_compiled_extensions(version: str | None = None) -> dict[str, CompiledExtension]:
    """Return a clean copy of built-in compiled extensions (excluding ``register_ig`` overlays)."""
    ver = normalize_fhir_version(version)
    with _BUNDLE_LOCK:
        _ensure_compiled_extensions_locked(ver)
        return dict(_BASE_COMPILED_EXTENSIONS[ver])


def reset_compiled_version_caches() -> None:
    """Reset all versioned live compiled profile/extension dicts back to built-in baselines."""
    with _BUNDLE_LOCK:
        for ver, base_profs in _BASE_COMPILED_PROFILES.items():
            live_profs = _COMPILED_PROFILES.get(ver)
            if live_profs is not None:
                live_profs.clear()
                live_profs.update(base_profs)
        for ver, base_exts in _BASE_COMPILED_EXTENSIONS.items():
            live_exts = _COMPILED_EXTENSIONS.get(ver)
            if live_exts is not None:
                live_exts.clear()
                live_exts.update(base_exts)


def default_tx_server_for_version(version: str | None = None) -> str:
    """Return the default HL7 terminology server URL for ``version`` without loading schemas."""
    if version in _VERSION_METADATA:
        return _VERSION_METADATA[version][1]
    ver = normalize_fhir_version(version)
    return _VERSION_METADATA[ver][1]


__all__ = [
    "DEFAULT_FHIR_VERSION",
    "SUPPORTED_FHIR_VERSIONS",
    "FhirVersion",
    "FhirVersionBundle",
    "default_tx_server_for_version",
    "get_base_compiled_extensions",
    "get_base_compiled_profiles",
    "get_compiled_extensions",
    "get_compiled_profiles",
    "get_version_bundle",
    "normalize_fhir_version",
    "reset_compiled_version_caches",
    "try_normalize_fhir_version",
]
