# FHIRlance

[![CI](https://github.com/damsonaldson/FHIRlance/actions/workflows/ci.yml/badge.svg)](https://github.com/damsonaldson/FHIRlance/actions/workflows/ci.yml)
[![CodeQL](https://github.com/damsonaldson/FHIRlance/actions/workflows/codeql.yml/badge.svg)](https://github.com/damsonaldson/FHIRlance/actions/workflows/codeql.yml)

High-performance **FHIR R4, R4B, and R5 structural & Implementation Guide profile validator** backed by Pydantic v2 (`pydantic-core` in Rust).

## Documentation
- **[CLI & Python API Reference](docs/usage.md)** — Full CLI flags, output formats, exit codes, and Python API examples.
- **[Package Architecture & Development Reference](docs/architecture.md)** — Internal module breakdown, schema codegen, and local quality-gate workflow.
- **[Terminology Validation Engine & TX Reference](docs/terminology.md)** — Offline grammars (UCUM, BCP-47, MIME, ISO-3166), 3,061 complete CodeSystems, 7,139 ValueSets, `ConceptMap` `$translate`, `--tx` modes, and L1/SQLite caching.
- **[Observability, Auditability & PHI-Free Telemetry](docs/observability.md)** — Strictly PHI-free structured JSON audit logs, W3C `traceparent`/`X-Request-Id` correlation, Prometheus `/metrics`, optional OpenTelemetry tracing (`fhirlance[otel]`), SHA-256 `X-FHIRlance-IG-Digest` provenance, and `/livez` + `/readyz` probes.
- **[Proof of Functional Equivalence & Test Suite](docs/equivalence-and-testing.md)** — HL7 `validator_cli.jar` equivalence matrix and test catalog (`3,734` items / `97.06%` coverage).
- **[Build & CI/CD Architecture](docs/ci-and-build.md)** — Ahead-of-time schema compilation, security gates, cross-platform CI pipeline, and OCI/GHCR container releases.
- **[Architecture & Product Roadmap](docs/roadmap.md)** — Footprint-prioritized roadmap (`v0.1.0`–`v1.0.0`) and HAPI FHIR integration design.
- **[FHIR Server Runtimes & Ingestion Architecture](docs/research-fhir-server-runtimes.md)** — Comparative research on open-source FHIR servers (HAPI, Medplum, IBM, Microsoft), deployment topologies, and Tier 3 integration architecture.
- **[Container & Orchestration Manifests](deploy/README.md)** — Minimal OCI [`Dockerfile`](Dockerfile), Docker Compose demo, and Kubernetes Pod sidecar + Envoy gateway manifests.
- **[Reference Integrations](integrations/hapi-fhir/README.md)** — Standalone Java 16+ [HAPI FHIR raw-byte interceptor](integrations/hapi-fhir/FhirLanceRawByteInterceptor.java) and declarative [Envoy `ext_authz` perimeter filter](integrations/envoy/envoy.yaml).
- **[Changelog](CHANGELOG.md)** — Release history (`v0.1.0`–`v1.0.0`).

## Coverage (TL;DR)
- **Multi-Version FHIR R4, R4B & R5**: Lazy versioned Pydantic v2 schema packages (`fhirlance.r4`, `fhirlance.r4b`, `fhirlance.r5`) covering **R4** (`146` resources, `606` resource + `55` datatype models, `198` profiles, `441` extensions), **R4B** (`141` resources, `625` + `55` models, `43` profiles, `398` extensions), and **R5** (`158` resources, `772` + `61` models, `66` profiles, `FHIRInteger64`), selectable via `--fhir-version {r4,r4b,r5}` or auto-detected from IG `package.json`.
- **Full FHIR Base Spec & Invariants**: Strict primitives (32-bit `FHIRInteger`, R5 64-bit `FHIRInteger64`, 1 MB `FHIRString`), `_primitive` extensions, `ext-1`, `38` base invariant sets / `91` rules, zero-`exec` AST-combinator FHIRPath, `Questionnaire`/`QuestionnaireResponse`, and recursive `Bundle` / `contained[]` validation.
- **Multi-IG Profile Engine**: **198 pre-compiled profiles** (`185` resource + `13` complex-type profiles, `3,579` rules, `441` extensions) across **HL7 R4 Core (`49`), CA-Baseline (`28`), CA Core (`34`), UV IPS (`33`), and US Core (`54`)**, plus dynamic runtime `-ig` loading (`.tgz`, folders, Bundles, StructureDefinitions), transitive `package.json` dependencies, `fhirlance pkg install`, `--enforce-must-support`, `--best-practice`, and `--unknown-profile`.
- **Terminology Validation Engine**: Built-in offline grammar validators (UCUM, BCP-47, MIME, ISO-3166), complete CodeSystems (`3,061` systems incl. `hl7.terminology.r4`), precompiled ValueSets (`7,139` ValueSets with `url|version` indexing, `CodeSystem.supplements`, `compose.include.filter`, `compose.exclude`, `expansion.contains`), `ConceptMap` & `$translate`, `--tx` (`local`, `remote`, `off`), and `--strict-extensible` with two-tier in-memory / SQLite caching.
- **Server Sidecar, Edge Filter, Observability & Bulk Streaming**: Persistent raw ASGI 3.0 daemon (`fhirlance serve` over Unix Domain Sockets `/run/fhirlance.sock` or HTTP with `/filter`, `/$validate`, `/metrics`, `/livez`, `/readyz`, `/healthz`, `/igs`), strictly PHI-free structured JSON audit logs (`--log-format`), W3C `traceparent` / `X-Request-Id` correlation, Prometheus metrics, optional OpenTelemetry OTLP tracing (`fhirlance[otel]`), deterministic SHA-256 `X-FHIRlance-IG-Digest` provenance headers & optional `OperationOutcome` provenance extension, zero-copy `mmap` byte-offset chunking & `--stream` `O(1)` NDJSON mode, standalone Java 16+ HAPI FHIR raw-byte interceptor, declarative Envoy `ext_authz` perimeter config, and turnkey OCI/Docker Compose/Kubernetes manifests.
- **Standard Output Formats**: Text, JSON, self-validating FHIR R4 `OperationOutcome`, **SARIF v2.1.0**, and **JUnit XML**.

## Performance & Benchmarks

Auto-updated on build via [`scripts/benchmark_performance.py`](scripts/benchmark_performance.py) (raw JSON: [`docs/benchmark-results.json`](docs/benchmark-results.json); full methodology: **[Equivalence & Testing](docs/equivalence-and-testing.md)**).

<!-- PERFORMANCE_BENCHMARK_START -->
**Release**: `v1.0.0` | **Python**: `3.13.18` | **Pydantic**: `v2.14.3` (Rust `pydantic-core`) | **Master Suite**: `3,734` pytest items (`3,722` offline, `97.06%` coverage) | **Updated**: `2026-12-07 23:19 UTC`

#### 1. Master Equivalence Dataset (`342` Resources, `146` R4 Types, `10` Invariants & `5` IGs)

| Validator / Mode | Batch (`342`) | Latency | Throughput | Speedup |
| :--- | ---: | ---: | ---: | ---: |
| **FHIRlance — Standard Mode** | **`43.84 ms`** | **`128.2 µs`** | **`7,801 /s`** | **`801.3x`** |
| **FHIRlance — FHIR Output (`OperationOutcome`) Mode** | **`48.31 ms`** | **`141.3 µs`** | **`7,079 /s`** | **`727.2x`** |
| **Official HL7 Baseline Validator** | `35.13 s` | `102.7 ms` | `9.74 /s` | `1.0x` |

<sub>Standard: `validate_resource()` · FHIR Output: `validate_to_operation_outcome()` · HL7 Baseline: `validator_cli.jar -version 4.0.1 -tx n/a`</sub>

#### 2. High-Volume NDJSON & Test Suite Throughput

| Workload | Volume | Elapsed | Throughput |
| :--- | ---: | ---: | ---: |
| **NDJSON Batch** (`validate_dataset`, JSON) | `1,000` res | **`161.65 ms`** | **`6,186 /s`** |
| **NDJSON Batch** (`--format operation-outcome`) | `1,000` res | **`166.65 ms`** | **`6,001 /s`** |
| **Offline Pytest Suite** (`not hl7_live`) | `3,722` items (`97.06%` cov) | `38.78 s` | **`96.0 items/s`** |
<!-- PERFORMANCE_BENCHMARK_END -->

#### 3. Live Server (`fhirlance serve`) & Bulk Streaming (`--stream`) Benchmarks (4-vCPU Linux VM)

| Workload | Topology / Volume | Throughput | Latency (p50 / p99) |
| :--- | :--- | ---: | ---: |
| **UDS `POST /filter`** (`Observation`, `204`) | 1 worker / 1 client | **`2,256 req/s`** | `437 µs` / `565 µs` |
| **UDS `POST /filter`** (`US Core Patient`, `204`) | 1 worker / 1 client | **`2,120 req/s`** | `461 µs` / `579 µs` |
| **UDS `POST /$validate`** (`Observation`, `200`) | 1 worker / 1 client | **`2,024 req/s`** | `479 µs` / `654 µs` |
| **TCP `POST /filter`** (`Observation`, `204`) | 1 worker / 1 client | **`2,122 req/s`** | `456 µs` / `601 µs` |
| **UDS `POST /filter`** (`Observation`, `204`) | **4 workers / 8 clients** | **`5,105 req/s`** | — |
| **`--stream --parallel` (`mmap` NDJSON)** | **`1.0 GiB` (`1,040,448` res)** | **`20,931 res/s`** (`20.6 MiB/s`) | `49.71 s` total |

## HL7 Equivalence & Testing (TL;DR)
- **Live `validator_cli.jar` Parity**: Verified against HL7's official Java reference validator (`-version 4.0.1 -tx n/a`) via `pytest -m hl7_live` (local JDK 17 + `FHIR_VALIDATOR_JAR` or the `hl7-equivalence` CI `workflow_dispatch` job) across all 146 R4 resource types, invariants, primitives, and IG profiles with **zero equivalence mismatches**.
- **Exhaustive Test Matrix**: **3,734 pytest items** (`3,722` offline + `12` `hl7_live`) at **97.06% branch coverage**, plus Hypothesis property-based fuzzing.
- **Details**: **[Proof of Functional Equivalence & Test Suite Architecture](docs/equivalence-and-testing.md)**.

## Quick Start (TL;DR)

```bash
# Install (with dev tools)
pip install -e ".[dev]"

# Validate a file or directory (parallel, base R4 + IG profiles, OperationOutcome output)
fhirlance path/to/data --parallel --operation-outcome -o outcome.json

# Validate with offline terminology engine (--tx local default) or remote server fallback
fhirlance path/to/data --tx local --strict-extensible

# Validate with custom runtime IGs (.tgz, folder, or cached package) and explicit profiles
fhirlance path/to/data -ig path/to/custom-ig.tgz --profile http://hl7.org/fhir/StructureDefinition/vitalsigns

# Install an IG package (with transitive package.json dependencies) to ~/.cache/fhirlance/packages/
fhirlance pkg install hl7.fhir.us.core.r4#8.0.1

# Validate with best-practice hints, Must Support enforcement, and unknown-profile handling
fhirlance path/to/data --best-practice --enforce-must-support --unknown-profile warning

# Stream multi-GB NDJSON in O(1) memory (with zero-copy mmap parallel chunking)
fhirlance path/to/bulk.ndjson --parallel --stream --format operation-outcome

# Validate FHIR R4B or R5 resources (or auto-detect from -ig package.json)
fhirlance path/to/r5-data --fhir-version r5

# Run the persistent ASGI/UDS validation sidecar (requires pip install "fhirlance[serve]")
fhirlance serve --uds /run/fhirlance.sock --workers 4
```

```python
from fhirlance import validate_dataset, validate_resource, validate_to_operation_outcome

# Validate R4 (default), R4B, or R5 with offline terminology checks
issues = validate_resource(resource_dict, tx="local")
r5_issues = validate_resource(r5_resource_dict, fhir_version="r5", tx="local")
outcome = validate_to_operation_outcome(resource_dict, tx="local")
report = validate_dataset("path/to/data", parallel=True, tx="local")
```

- **Full CLI flags, exit codes & Python API**: **[CLI & Python API Reference](docs/usage.md)**.

## Architecture & CI/CD (TL;DR)
- **Ahead-of-Time Codegen + Rust Hot Path**: `scripts/generate_models.py` compiles HL7 FHIR packages into `types.py`, `resources.py`, and `profiles.py` with zero runtime schema I/O and no Python `@model_validator(mode="before")` on `FHIRBaseModel`.
- **Quality, Security & Release Gates**: Enforces pre-commit hooks (`.pre-commit-config.yaml`), `ruff`, strict `mypy` (`pydantic.mypy`), `pytest --cov-fail-under=95` across Linux/Windows (Python 3.10–3.13), `pip-audit`, CodeQL, clean-room wheel smoke tests, and tag-triggered GitHub Releases with opt-in PyPI Trusted Publishing and GHCR OCI container publishing (`release.yml`).
- **Details**: **[Package Architecture & Development Reference](docs/architecture.md)** and **[Build & CI/CD Architecture](docs/ci-and-build.md)**.

## Roadmap & HAPI FHIR Integration (TL;DR)
- **Baseline (`v0.1.0` — Done)**: All 146 R4 resources, 39 datatypes, 183 IG profiles, dynamic `-ig`, local/SQLite TX (`hl7.terminology.r4` + 5 IGs), and `OperationOutcome`/SARIF/JUnit output.
- **Tier 1 (`v0.2.0` — Done)**: Extension `StructureDefinition`s, full slicing (all 5 discriminators, slice `max`, `closed`/`ordered`, nested sub-slicing), `Bundle` reference/`targetProfile` graph & outer `Bundle` validation, and complex datatype bindings.
- **Tier 2 (`v0.3.0` — Done)**: Core R4 conformance/form/terminology resources (`Questionnaire`/`QuestionnaireResponse` `que-*`/`enableWhen`/`answerOption`, `CapabilityStatement`/`OperationDefinition`/`SearchParameter`, `ConceptMap` `$translate`, `Subscription`, `TestScript`, `StructureMap`, `GraphDefinition`, `MolecularSequence`, `MedicinalProduct*`, `VerificationResult`), zero-`exec` AST-combinator FHIRPath (`fhirpath.py`) + `38` base invariant sets (`91` rules), `maxLength`/`minValue`/`maxValue`/`type.profile`, transitive `package.json` IG dependencies & `fhirlance pkg install`, versioned canonicals (`url|version`), `CodeSystem.supplements`, `compose.include.filter`/`exclude`/`expansion.contains`, `--best-practice`, `--enforce-must-support`, and `--unknown-profile`.
- **Tier 3 (`v0.4.0` — Done)**: `fhirlance serve` persistent raw ASGI 3.0 `$validate`/`/filter` daemon (Unix Domain Sockets & HTTP), standalone Java 16+ HAPI FHIR raw-byte interceptor (`FhirLanceRawByteInterceptor.java`), declarative Envoy `ext_authz` perimeter filter, zero-copy `mmap` byte-offset chunking & `--stream` `O(1)` NDJSON mode, and turnkey OCI `Dockerfile` / Docker Compose / Kubernetes manifests + gated GHCR publishing.
- **Tier 4 (`v1.0.0` — Done)**: Multi-version **FHIR R4 (`146`), R4B (`141`), and R5 (`158`)** lazy versioned schema packages (`fhirlance.r4`, `fhirlance.r4b`, `fhirlance.r5`), `--fhir-version {r4,r4b,r5}`, `FHIRInteger64`, IG `fhirVersions` auto-detection, PEP 639 packaging, and automated GHCR OCI container publishing (Python-first; native Rust C-ABI / Panama FFI deferred unless zero-sidecar JVM embedding is required).
- **Details**: **[Architecture & Product Roadmap](docs/roadmap.md)**.

## License
`Required Notice: Copyright (c) 2026 Brightwood Consulting Group Limited (https://github.com/damsonaldson/FHIRlance)`

Licensed under **[PolyForm Noncommercial License 1.0.0](LICENSE)** (`PolyForm-Noncommercial-1.0.0`) for noncommercial, personal, research, educational, charitable, and public-health uses (see [NOTICE](NOTICE)). For commercial production licensing or enterprise support, contact **Brightwood Consulting Group Limited**.
