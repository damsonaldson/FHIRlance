# FHIRlance Architecture & Development Reference

This document describes the **internal module architecture** of `src/fhirlance/` and the **build, code-generation, and local quality-gate workflows**.

For other topics, see:
- **[CLI & Python API Reference](usage.md)**
- **[Terminology Validation Engine & TX Reference](terminology.md)**
- **[Observability, Auditability & PHI-Free Telemetry](observability.md)**
- **[Proof of Functional Equivalence & Test Suite Architecture](equivalence-and-testing.md)**
- **[Build & CI/CD Architecture](ci-and-build.md)**
- **[Architecture & Product Roadmap](roadmap.md)**
- **[FHIR Server Runtimes & Ingestion Architecture](research-fhir-server-runtimes.md)**

---

## 1. Package Architecture (`src/fhirlance/`)

```mermaid
flowchart TB
    CLI["cli.py · fhirlance / pkg / serve"] --> DS["dataset.py · Strict JSON, mmap NDJSON & ProcessPool"]
    CLI --> PKG["pkg_manager.py · Registry & Transitive IG Cache"]
    CLI --> SRV["server.py · Raw ASGI 3.0 UDS/HTTP Daemon"]
    API["__init__.py / validator.py · Public Facade"] --> RV["resource_validator.py · Orchestrator & Recursion"]
    DS --> RV
    SRV --> RV

    RV --> BASE["base.py · Rust pydantic-core Hot Path & Primitives"]
    RV --> MODELS["types.py & resources.py · 661 Generated Models"]
    RV --> PE["primitive_extensions.py · Lazy _primitive Fallback"]
    RV --> INV["invariants.py · Core FHIRPath & dom-2..5 Fast-Path"]
    RV --> SINV["specialized_invariants.py · Resource & Subscription Checks"]
    RV --> QUEST["questionnaire.py · Questionnaire & Response Semantics"]
    RV --> PROF["profile_engine.py · 198 Profiles / 3,579 Rules"]

    PROF --> FP["fhirpath.py · Zero-Exec AST-Combinator Engine"]
    PROF --> SLICE["slicing_spec.py · Discriminators & Sub-Slicing"]
    PROF --> EXT["extension_spec.py & extensions.py · 441 Extensions"]
    PROF --> IG["ig_loader.py · Runtime IGs & Inheritance"]

    RV --> TERM["terminology.py · Grammars & L1/L2 TxClient"]
    TERM --> VSE["vs_expansion.py · Filters, Supplements & Exclusions"]
    TERM --> CM["conceptmap.py · ConceptMap & $translate"]
    PROF --> PROFS["profiles.py · 3,061 CodeSystems & 7,139 ValueSets"]
    TERM --> PROFS
    VSE --> PROFS

    RV --> FMT["formatters.py · OperationOutcome, SARIF, JUnit, JSON"]
```

| Module | Role & Responsibilities |
| :--- | :--- |
| [`versions.py`](../src/fhirlance/versions.py) | Lazy multi-version FHIR registry (`FhirVersion`, `FhirVersionBundle`, `get_version_bundle`, `normalize_fhir_version`) dispatching between `fhirlance.r4`, `fhirlance.r4b`, and `fhirlance.r5` without eager import overhead. |
| [`r4/`](../src/fhirlance/r4/), [`r4b/`](../src/fhirlance/r4b/), [`r5/`](../src/fhirlance/r5/) | Auto-generated versioned Pydantic v2 schema packages (`types.py`, `resources.py`, `profiles.py`) for **R4** (`146` resources), **R4B** (`141` resources), and **R5** (`158` resources). Top-level `types.py`, `resources.py`, and `profiles.py` re-export `r4` for backward compatibility. Never hand-edit. |
| [`base.py`](../src/fhirlance/base.py) | `FHIRBaseModel` (pure Rust `pydantic-core` hot path with `extra="forbid"`), `ExtensionBase` (`ext-1`), `DomainResourceBase`, and strict FHIR primitive types (`FHIRDate`, `FHIRDateTime`, `FHIRInstant`, `FHIRTime`, `FHIRId`, `FHIRCode`, 32-bit `FHIRInteger`, R5 64-bit `FHIRInteger64`, 1 MB `FHIRString`, `FHIRPositiveInt`, `FHIRUnsignedInt`). |
| [`types.py`](../src/fhirlance/types.py) & [`resources.py`](../src/fhirlance/resources.py) | Auto-generated Pydantic v2 models for all **39 complex datatypes** (including `SimpleQuantity`), **146 FHIR R4 resources**, and BackboneElement sub-models (**661 distinct `BaseModel` subclasses**: `606` in `resources.py`, `55` in `types.py`). Never hand-edit. |
| [`profiles.py`](../src/fhirlance/profiles.py) | Auto-generated Implementation Guide profile constraint definitions (**198 profiles** — `185` resource + `13` complex-type profiles — and **3,579 compiled rules** across 5 IGs), **441 `EXTENSION_CONSTRAINTS`**, **38 `BASE_RESOURCE_CONSTRAINTS`**, and terminology tables (**3,061 `COMPLETE_CODE_SYSTEMS`**, **7,139 `VALUE_SET_SPECS`**, `BASE_RESOURCE_BINDINGS`, `COMPLEX_TYPE_BINDINGS`). Never hand-edit. |
| [`profile_engine.py`](../src/fhirlance/profile_engine.py) | Typed, pre-compiled `StructureDefinition` constraint evaluator (`required`, `forbidden`, `max_one`, `fixed[x]`, `pattern[x]`, `[x]` type narrowing, `Reference.targetProfile` / `aggregation`, `required` / `preferred` ValueSet bindings, `mustSupport`, `max_length`, `value_bounds`, `element_profiles`, FHIRPath `constraints`, and full discriminator slicing). |
| [`fhirpath.py`](../src/fhirlance/fhirpath.py) | Pure-Python, zero-`exec` AST-combinator FHIRPath R4 evaluation engine used for `StructureDefinition.element.constraint` invariants and dynamic profile expressions. |
| [`slicing_spec.py`](../src/fhirlance/slicing_spec.py) | Compiled slicing dataclasses and discriminator evaluators (`value`, `pattern`, `type`, `profile`, `exists`), slice `min`/`max` cardinality, `closed`/`openAtEnd`/`ordered` rules, and nested sub-slicing. |
| [`extension_spec.py`](../src/fhirlance/extension_spec.py) & [`extensions.py`](../src/fhirlance/extensions.py) | First-class Extension `StructureDefinition` compilation and validation (`context`, `value[x]` types & ValueSet bindings, complex sub-extension slices, and `modifierExtension` `isModifier` / unknown-modifier checks). |
| [`ig_loader.py`](../src/fhirlance/ig_loader.py) | Runtime Implementation Guide loader supporting `.tgz` tarballs, unpacked directories, `Bundle`s, `StructureDefinition`s, `ConceptMap`s, and `~/.fhir/packages` / `~/.cache/fhirlance/packages` semver resolution with `baseDefinition` inheritance merging. |
| [`pkg_manager.py`](../src/fhirlance/pkg_manager.py) | FHIR IG package resolver and safe installer (`fhirlance pkg install <id>#<version>`) with recursive `package.json` dependency resolution into `~/.cache/fhirlance/packages/`. |
| [`invariants.py`](../src/fhirlance/invariants.py) | Core FHIRPath invariant dispatchers (`txt-1`, `dom-2`–`dom-5` fast-path for `DomainResource.contained[]`, `pat-1`, `obs-6`, `obs-7`, `con-4`, `bdl-1`–`bdl-5`, `bdl-7`–`bdl-12`). |
| [`specialized_invariants.py`](../src/fhirlance/specialized_invariants.py) | Specialized FHIR R4 resource invariants and `Subscription` semantic checks. |
| [`questionnaire.py`](../src/fhirlance/questionnaire.py) | Semantic validation for FHIR R4 `Questionnaire` (`que-1`–`que-13`, `enableWhen`, `answerValueSet`) and `QuestionnaireResponse` cross-validation (`qrs-1`, `Bundle` / `contained[]` / `questionnaire_resource` resolution). |
| [`primitive_extensions.py`](../src/fhirlance/primitive_extensions.py) | Lazy `_primitive` JSON extension fallback invoked only when `extra="forbid"` encounters a `_field` companion property. |
| [`formatters.py`](../src/fhirlance/formatters.py) | Self-validating FHIR R4 `OperationOutcome`, OASIS SARIF v2.1.0, JUnit XML, JSON, and human-readable text report formatters. |
| [`resource_validator.py`](../src/fhirlance/resource_validator.py) | Single-resource validation orchestrator, single-pass coding/extension traversal, `Bundle` reference symbol table (`fullUrl` / `#contained`), `--best-practice` / `--enforce-must-support` / `--unknown-profile` evaluation, and depth-guarded (`max_depth=16`) recursive `Bundle.entry[].resource` and `DomainResource.contained[]` validator. |
| [`terminology.py`](../src/fhirlance/terminology.py) | Offline grammar validation (UCUM, BCP-47, MIME, ISO-3166), local complete CodeSystems (`3,061`), ValueSet binding validation (`7,139` specs with `url\|version` fallback), and two-tier L1 in-memory / L2 SQLite remote caching client. |
| [`vs_expansion.py`](../src/fhirlance/vs_expansion.py) | Shared ValueSet expansion, `CodeSystem.supplements` merging, hierarchy traversal, `compose.include.filter` operators (`exists`, `generalizes`, `child-of`, `not-in`, `is-a`, `descendent-of`, `is-not-a`, `=`, `in`, `regex`), `compose.exclude`, and `expansion.contains` evaluation. |
| [`conceptmap.py`](../src/fhirlance/conceptmap.py) | FHIR R4 `ConceptMap` parsing, `ConceptMapRegistry` indexing, and local-first / remote-fallback `$translate` evaluation. |
| [`dataset.py`](../src/fhirlance/dataset.py) | Strict JSON (`NaN`/`Infinity`-rejecting) loader, outer `Bundle` validation, zero-copy `mmap` byte-offset chunking (`NdjsonByteChunk`, `compute_ndjson_byte_chunks`), `O(1)` streaming (`stream_validate_dataset`), and sequential/multi-process (`ProcessPoolExecutor`) dataset runner for `.json`, `.ndjson`, and directories. |
| [`server.py`](../src/fhirlance/server.py) | Zero-framework raw ASGI 3.0 HTTP/UDS validation daemon (`FHIRLanceASGIApp`, `fhirlance serve`) exposing `/filter` (fast-path `204`/`422` + Envoy prefix mode), `/$validate`, `/{resourceType}/$validate`, `/metrics`, `/livez`, `/readyz`, `/healthz`, and `/igs`, with deterministic provenance headers and optional `OperationOutcome` provenance extension. |
| [`observability.py`](../src/fhirlance/observability.py) | Strictly PHI-free structured JSON/text audit logger (`AuditLogger`, `AuditLogRecord`), W3C `traceparent` / `X-Request-Id` propagation, deterministic SHA-256 `ig_digest` provenance, zero-dependency thread-safe Prometheus `MetricsRegistry`, `ContextVar`-bridged terminology telemetry (`TxTelemetryContext`), and optional OpenTelemetry OTLP tracing (`OTelTracerAdapter`). |
| [`validator.py`](../src/fhirlance/validator.py) | Public validation facade re-exported by `fhirlance`. |
| [`cli.py`](../src/fhirlance/cli.py) | `fhirlance`, `fhirlance pkg`, and `fhirlance serve` command-line entrypoints. |

---

## 2. Build, Codegen & Local Quality Gate

### 2.1 Schema Compilation & Benchmark Scripts (`scripts/`)

```bash
# Regenerate types.py, resources.py, and profiles.py from ~/.fhir/packages
python scripts/generate_models.py

# Run performance benchmarks and update README.md, docs/equivalence-and-testing.md, and docs/benchmark-results.json
python scripts/benchmark_performance.py --update-docs

# Re-run live HL7 validator_cli.jar baseline benchmark and update docs
python scripts/benchmark_performance.py --run-hl7-live --update-docs
```

### 2.2 Local Development & Quality Gate

Install development dependencies (`ruff`, `mypy`, `pytest-cov`, `hypothesis`, `pip-audit`, `build`, `twine`):
```bash
pip install -e ".[dev]"
```

Run the full local quality gate:
```bash
ruff check .
ruff format --check .
mypy
pytest -m "not hl7_live" --cov --cov-report=term-missing --cov-fail-under=95
pip-audit
```

Run live HL7 `validator_cli.jar` equivalence tests (requires Java + `validator_cli.jar`):
```bash
pytest -m hl7_live -v -s
```
