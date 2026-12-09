# Changelog

All notable changes to **FHIRlance** are documented in this file.

The format is based on [Keep a Changelog](https://keepachangelog.com/en/1.1.0/), and this project adheres to [Semantic Versioning](https://semver.org/spec/v2.0.0.html).

---

## [Unreleased]

### Added (Enterprise Observability, Auditability & PHI-Free Telemetry)
- **PHI-Free Structured Audit Logging (`OBS-1`)**:
  - Added [`observability.py`](src/fhirlance/observability.py) (`AuditLogger`, `AuditLogRecord`, `TraceContext`, `extract_issue_metadata`) and `--log-format {json,text}` on `fhirlance serve` (defaulting to `json` in OCI containers via `FHIRLANCE_LOG_FORMAT=json`) while disabling duplicate raw `uvicorn` access logs (`access_log=False`).
  - Enforces a strict 21-field PHI-free allowlist schema for all validation and rejection logs (never emitting request/response bodies, `OperationOutcome.issue[].diagnostics`, `resource.id`, `Coding.display`, or exception literals) while keeping full unredacted `OperationOutcome` diagnostics for authenticated clinical callers.
  - Propagates W3C `traceparent` and `X-Request-Id` (generating UUIDv4 when absent or unsafe) across response headers and structured audit logs.
- **Prometheus `/metrics` & Optional OpenTelemetry Tracing (`OBS-2`)**:
  - Exposed `GET/HEAD /metrics` (`text/plain; version=0.0.4; charset=utf-8`) backed by a zero-dependency thread-safe `MetricsRegistry` emitting `fhirlance_validations_total`, `fhirlance_validation_duration_seconds`, `fhirlance_validation_issues_total`, `fhirlance_tx_lookups_total`, `fhirlance_tx_remote_duration_seconds`, and `fhirlance_body_rejected_total`.
  - Wired `ContextVar`-scoped terminology telemetry (`TxTelemetryContext`) into [`terminology.py`](src/fhirlance/terminology.py) to track `local`, `l1`, `l2`, and `remote` lookups plus remote lookup latency with zero overhead outside `fhirlance serve`.
  - Added optional `fhirlance[otel]` extra and `--otel-endpoint` / `OTEL_EXPORTER_OTLP_ENDPOINT` support (`OTelTracerAdapter`) linking Envoy/HAPI parent spans via `traceparent` to FHIRlance validation and remote TX child spans.
- **Deterministic Provenance & Split `/livez` / `/readyz` Probes (`OBS-3`)**:
  - Computed deterministic startup `ig_digest` (SHA-256 over FHIR version, sorted IG sources, compiled profiles, and extensions) exposed via `X-FHIRlance-Version`, `X-FHIRlance-IG-Digest`, `X-FHIRlance-TX-Mode`, `X-Request-Id`, and `traceparent` headers on `/filter` and `/$validate` responses, as well as `/readyz`, `/healthz`, and `/igs`.
  - Added `--include-provenance-extension` to attach a self-validating FHIR complex provenance `extension` to returned `OperationOutcome` payloads.
  - Added split `GET/HEAD /livez` and `GET/HEAD /readyz` probes while keeping `/healthz` as a backward-compatible alias.

---

## [1.0.0] - 2026-12-07

### Added (Tier 4 — Multi-Version FHIR R4, R4B & R5 Support)
- **Versioned Schema Packages (`fhirlance.r4`, `fhirlance.r4b`, `fhirlance.r5`)**:
  - Parameterized [`scripts/generate_models.py`](scripts/generate_models.py) (`VersionTarget`) to compile isolated Pydantic v2 schema packages for **FHIR R4** (`146` resources, `606` resource models, `55` datatype models, `198` profiles, `441` extensions, `3,061` CodeSystems, `7,139` ValueSets), **FHIR R4B** (`141` resources, `625` resource models, `55` datatype models, `43` profiles, `398` extensions, `2,597` CodeSystems, `6,358` ValueSets), and **FHIR R5** (`158` resources, `772` resource models, `61` datatype models, `66` profiles, `2,720` CodeSystems, `6,655` ValueSets).
  - Kept top-level `fhirlance.resources`, `fhirlance.types`, and `fhirlance.profiles` as zero-overhead backward-compatible R4 re-export shims.
- **Lazy Multi-Version Registry & Auto-Detection**:
  - Added [`versions.py`](src/fhirlance/versions.py) (`FhirVersion`, `FhirVersionBundle`, `DEFAULT_FHIR_VERSION`, `SUPPORTED_FHIR_VERSIONS`, `normalize_fhir_version`, `get_version_bundle`) so `r4b` and `r5` packages load lazily on first use without increasing R4 import latency.
  - Added `--fhir-version {r4,r4b,r5}` to `fhirlance` and `fhirlance serve`, `fhir_version` parameter across Python APIs (`validate_resource`, `validate_dataset`, `stream_validate_dataset`, `validate_to_operation_outcome`, `ServerConfig`), and automatic `fhirVersions` detection from IG `package.json` (`detect_ig_fhir_version`, `resolve_effective_fhir_version` in [`ig_loader.py`](src/fhirlance/ig_loader.py)).
  - Added R5 primitive `FHIRInteger64` (`base.py`) and R5 `ConceptMap` target canonical / relationship semantics (`conceptmap.py`).
  - Added [`tests/test_multi_version.py`](tests/test_multi_version.py) and extended CI clean-wheel & OCI container smoke tests to verify R4, R4B, and R5 end to end.
- **Live Tier 3 Benchmarks & GHCR Publishing**:
  - Verified live `fhirlance serve` UDS/TCP latency (`~437 µs` p50 single-worker UDS, `5,105 req/s` 4-worker concurrent) and `mmap --stream --parallel` throughput on a `1.0 GiB` NDJSON dataset (`1,040,448` resources in `49.71 s`, `20,931 res/s`).
  - Enabled `ENABLE_GHCR_PUBLISH=true` for automated multi-arch OCI container publishing to `ghcr.io/damsonaldson/fhirlance`.

### Changed & Fixed
- **PEP 639 License Metadata**: Migrated `pyproject.toml` to `license = "PolyForm-Noncommercial-1.0.0"`, `license-files = ["LICENSE", "NOTICE"]`, `setuptools>=77.0.0`, and `twine>=6.1.0` (eliminating `setuptools` deprecation warnings).
- **CI & Test Stability**: Bumped Docker GitHub Actions (`setup-qemu-action@v4`, `setup-buildx-action@v4`, `login-action@v4`, `metadata-action@v6`, `build-push-action@v7`), unpinned `docker/build-push-action@v` in `tests/test_integrations_and_manifests.py`, and fixed an intermittent Windows Winsock `RST` (`WinError 10054`) race on early `413` in `tests/test_server.py`.

---

## [0.4.0] - 2026-12-02

### Added (Tier 3 — Server Sidecar, Reference Integrations, Containers & `mmap` Streaming)
- **Persistent ASGI / UDS Validation Daemon (`fhirlance serve`)**:
  - Added [`server.py`](src/fhirlance/server.py) (`FHIRLanceASGIApp`, `ServerConfig`, `ServeBindOptions`, `create_app`, `run_server`) and `fhirlance serve` CLI subcommand with optional `fhirlance[serve]` extra (`uvicorn>=0.30.0`, zero web-framework overhead).
  - Supports Unix Domain Sockets (`--uds /run/fhirlance.sock`) and TCP (`--host`/`--port`), pre-forked multi-worker pools (`--workers N`), `--max-body-bytes` protection (`413`), and single-pass resource & `Bundle` validation with `X-FHIR-Profile` / `?profile=` overrides.
  - Exposes ingestion fast-path (`POST/PUT /filter`, Envoy `/filter/*` prefix mode returning `204` or `422` + `OperationOutcome`), standards-compliant `$validate` (`POST /$validate`, `POST /{resourceType}/$validate` with raw resources or `Parameters` wrappers), `GET/HEAD /healthz`, and `GET/HEAD /igs`.
- **Zero-Copy `mmap` NDJSON Chunking & `--stream` `O(1)` Mode**:
  - Added `NdjsonByteChunk`, `StreamRecordResult`, `compute_ndjson_byte_chunks`, `iter_ndjson_byte_chunks`, and `stream_validate_dataset` in [`dataset.py`](src/fhirlance/dataset.py) with `format_stream_record` in [`formatters.py`](src/fhirlance/formatters.py).
  - Added `--stream` CLI flag (compatible with `--parallel`, `-o`, `text`, `json`, `operation-outcome`, and `stdin` via `-`) for multi-GB NDJSON bulk validation in `O(1)` memory.
- **Reference Server & Gateway Integrations**:
  - Added standalone single-file Java 16+ HAPI FHIR raw-byte interceptor ([`integrations/hapi-fhir/FhirLanceRawByteInterceptor.java`](integrations/hapi-fhir/FhirLanceRawByteInterceptor.java)) using `UnixDomainSocketAddress`, `Pointcut.SERVER_INCOMING_REQUEST_POST_PROCESSED`, and fail-closed `HTTP 503` + `OperationOutcome` default (`FHIRLANCE_FAIL_CLOSED=false` fail-open toggle).
  - Added declarative Envoy `ext_authz` perimeter filter configuration ([`integrations/envoy/envoy.yaml`](integrations/envoy/envoy.yaml)) targeting `fhirlance serve` over `/run/fhirlance.sock` using `/filter` prefix mode with fail-closed `503` error handling.
- **Turnkey OCI Container, Orchestration Manifests & GHCR Publishing**:
  - Added minimal multi-stage non-root [`Dockerfile`](Dockerfile) (installing `.[serve]`) and [`.dockerignore`](.dockerignore).
  - Added [`deploy/docker-compose.yml`](deploy/docker-compose.yml) (Envoy + `fhirlance serve` UDS + HAPI FHIR demo) and Kubernetes manifests ([`deploy/kubernetes/pod-hapi-sidecar.yaml`](deploy/kubernetes/pod-hapi-sidecar.yaml), [`deploy/kubernetes/deployment-envoy-gateway.yaml`](deploy/kubernetes/deployment-envoy-gateway.yaml)).
  - Added opt-in multi-arch (`linux/amd64`, `linux/arm64`) GHCR container publish job (`publish-ghcr`, gated by `ENABLE_GHCR_PUBLISH=true`) in [`.github/workflows/release.yml`](.github/workflows/release.yml).

---

## [0.3.0] - 2026-11-27

### Added (Tier 2 — Core R4 Conformance, Forms, Terminology & IG Ecosystem)
- **Specialized FHIR R4 Resources & Forms**:
  - Added [`questionnaire.py`](src/fhirlance/questionnaire.py) for `Questionnaire` (`enableWhen`, `answerOption`, `answerValueSet`) and `QuestionnaireResponse` cross-validation via `Bundle`, `contained[]`, and explicit `questionnaire_resource`.
  - Added [`specialized_invariants.py`](src/fhirlance/specialized_invariants.py) enforcing specialized resource invariants (`Questionnaire` `que-1`–`que-13`, `QuestionnaireResponse` `qrs-1`, `CapabilityStatement`, `OperationDefinition`, `SearchParameter`, `ConceptMap`, `TestScript`, `StructureMap`, `MolecularSequence`, and `Subscription`), alongside full R4 structural models in `resources.py` for `GraphDefinition`, `MedicinalProduct*`, and `VerificationResult`.
  - Added [`conceptmap.py`](src/fhirlance/conceptmap.py) providing `ConceptMap` parsing, `ConceptMapRegistry`, and local-first / remote-fallback `$translate` (`translate_code`), paired with IG `ConceptMap` extraction (`load_ig_concept_maps`) in [`ig_loader.py`](src/fhirlance/ig_loader.py).
- **Zero-`exec` AST-Combinator FHIRPath & Best Practices**:
  - Added [`fhirpath.py`](src/fhirlance/fhirpath.py) pure-Python AST-combinator FHIRPath R4 evaluator wired into [`invariants.py`](src/fhirlance/invariants.py) (`38` base invariant sets / `91` rules) and [`profile_engine.py`](src/fhirlance/profile_engine.py).
  - Added `--best-practice` / `best_practice=True` flag for non-blocking HL7 best-practice diagnostics (`dom-6` narrative, `Observation.performer`, `preferred` ValueSet bindings).
- **Remaining `ElementDefinition` Constraints & Base Model Hardening**:
  - Added enforcement for `maxLength`, `minValue[x]` / `maxValue[x]`, `type.profile` (profiled datatypes including `SimpleQuantity`), empty-list `min >= 1`, 32-bit `FHIRInteger`, 1 MB `FHIRString`, and `--enforce-must-support` / `enforce_must_support=True`.
  - Expanded precompiled schemas in `profiles.py` to `198` profiles (`3,579` core rules across R4 Core `49`, CA-Baseline `28`, CA Core `34`, UV IPS `33`, US Core `54`, plus `preferred_bindings` and `element_profiles`) and `441` Extension `StructureDefinition`s.
- **Transitive IG & Terminology Completeness**:
  - Added [`pkg_manager.py`](src/fhirlance/pkg_manager.py) and `fhirlance pkg install <id>#<version>` with recursive `package.json` dependency resolution into `~/.cache/fhirlance/packages/`.
  - Added [`vs_expansion.py`](src/fhirlance/vs_expansion.py) supporting `CodeSystem.supplements`, `ValueSet.compose.include.filter` (`exists`, `generalizes`, `child-of`, `not-in`, `is-a`, `descendent-of`, `is-not-a`, `=`, `in`, `regex`), `compose.exclude`, `expansion.contains`, and versioned canonicals (`url|version`), expanding compiled terminology to `3,061` CodeSystems and `7,139` ValueSets.
  - Added `--unknown-profile {ignore,warning,error}` CLI/API option.
- **Release Engineering & Documentation**:
  - Added tag-triggered GitHub Release workflow ([`.github/workflows/release.yml`](.github/workflows/release.yml)) with opt-in PyPI Trusted Publishing (`ENABLE_PYPI_PUBLISH=true`).
  - Documented [Differences from the Official HL7 Validator](docs/equivalence-and-testing.md#13-differences-from-the-official-hl7-validator), [FHIR Server Runtimes & Ingestion Architecture](docs/research-fhir-server-runtimes.md), split [CLI & Python API Reference](docs/usage.md) and [Architecture & Development Reference](docs/architecture.md), and added `NOTICE` and `CHANGELOG.md`.

### Fixed
- **Real-World Ontario Health IG Hardening (`ca.on.dhdr.r4.v4#4.0.0`, `ca.on.mi.r4#1.0.0-snapshot6`)**:
  - Normalized single `str` / `Path` inputs in `register_ig()` and IG loader functions rather than iterating string characters.
  - Supported `CanonicalResource` / `MetadataResource` supertypes and `<canonical-url>#<ElementPath>` context expressions in `extensions.py`.
  - Treated valid codes from `COMPLETE_CODE_SYSTEMS` extending a subset `extensible` ValueSet as non-blocking warnings (unless `--strict-extensible`).
  - Treated unexpanded empty `vs_spec` stubs as local pass-through under `--tx local`.
  - Added British imperial and yard UCUM bracketed units (`[foz_br]`, `[gal_br]`, `[pt_br]`, `[qt_br]`, `[syd_i]`, `[cyd_i]`) to offline UCUM validation.

### Changed
- **Relicensed** from `CC BY-NC 4.0` to **PolyForm Noncommercial License 1.0.0** (`PolyForm-Noncommercial-1.0.0`), Copyright (c) 2026 Brightwood Consulting Group Limited, with patent grant, software warranty disclaimers, and explicit noncommercial organization/personal/research terms.

---

## [0.2.0] - 2026-11-16

*(Tier 1 — Highest-Footprint Core Structures; development milestone merged on `main` ahead of the first tagged `v0.3.0` release.)*

### Added
- **First-Class Extension `StructureDefinition` Validation**: Added [`extension_spec.py`](src/fhirlance/extension_spec.py) and [`extensions.py`](src/fhirlance/extensions.py) to validate extension `context`, `value[x]` types and bindings, complex sub-extension slices, and `modifierExtension` rules.
- **Complete Slicing Semantics**: Added [`slicing_spec.py`](src/fhirlance/slicing_spec.py) and slicing evaluation in [`profile_engine.py`](src/fhirlance/profile_engine.py) for `value`, `pattern`, `type`, `profile`, and `exists` discriminators, slice `min`/`max`, `closed`/`openAtEnd`/`ordered` rules, and nested sub-slicing.
- **`Bundle` Reference Graph & Outer `Bundle` Validation**: Indexed `Bundle.entry[].fullUrl` and `contained[].id` to validate `Reference.type`, `targetProfile`, `aggregation`, and outer `Bundle` invariants (`bdl-1`–`bdl-12`).
- **Complex Datatype Element Bindings & Single-Pass Scan**: Extracted and enforced ValueSet bindings on complex datatypes via a single-pass coding and extension traversal in [`resource_validator.py`](src/fhirlance/resource_validator.py).

---

## [0.1.0] - 2026-11-14

*(Baseline — Initial public repository milestone.)*

### Added
- Compiled all **146 FHIR R4 resources** and **39 complex datatypes** into Pydantic v2 models backed by Rust `pydantic-core` (keeping `FHIRBaseModel` free of Python `@model_validator(mode="before")`, with lazy `_primitive` fallback in [`primitive_extensions.py`](src/fhirlance/primitive_extensions.py)).
- Compiled **183 IG profiles** across HL7 R4 Core, CA-Baseline, CA Core, UV IPS, and US Core, plus dynamic runtime `-ig` loading (`.tgz`, unpacked folders, `Bundle`s, `StructureDefinition`s).
- Added terminology engine ([`terminology.py`](src/fhirlance/terminology.py)) with offline UCUM/BCP-47/BCP-13/ISO-3166 grammars, `hl7.terminology.r4` complete CodeSystems, `--tx local|remote|off`, `--strict-extensible`, and L1/SQLite L2 caching.
- Added `fhirlance` CLI ([`cli.py`](src/fhirlance/cli.py)), multiprocessing dataset runner ([`dataset.py`](src/fhirlance/dataset.py)), and `OperationOutcome`, SARIF v2.1.0, JUnit XML, JSON, and text output formatters ([`formatters.py`](src/fhirlance/formatters.py)).
