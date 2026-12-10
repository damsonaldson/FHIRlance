# FHIRlance Product Roadmap

> [!NOTE]
> **Living Document — Forward-Looking Only**: This roadmap communicates **where FHIRlance is going** using a theme- and outcome-based **Now / Next / Later** horizon model without artificial delivery dates. For what has already shipped, see the **[Changelog](../CHANGELOG.md)** (`v0.1.0`–`v1.0.0` + unreleased observability on `main`) and the **[Equivalence & Testing Reference](equivalence-and-testing.md)**.

## Vision & Current Baseline

FHIRlance exists to make **high-assurance HL7 FHIR validation fast enough to sit in the synchronous critical path** of clinical data pipelines, API gateways, and FHIR servers—without sacrificing equivalence against the official HL7 Java `validator_cli.jar`.

As of `v1.0.0` (plus the observability suite landed on `main`), FHIRlance validates FHIR **R4, R4B, and R5** resources, profiles, extensions, slicing, `Bundle` graphs, FHIRPath invariants, and offline terminologies at **~120–130 µs/resource** in-process, streams multi-GB NDJSON in `O(1)` memory via `mmap`, and runs as a persistent UDS/HTTP sidecar (`fhirlance serve`) with HAPI FHIR and Envoy integrations.

---

## Prioritization Principles

Every roadmap candidate is evaluated against four engineering and product guardrails:

1. **Real-World FHIR Footprint First**: Prioritize capabilities that unblock the largest share of production clinical, public-health, and enterprise FHIR deployments.
2. **Preserve the Rust Hot Path (`pydantic-core`)**: Never introduce Python-side per-resource overhead that erodes sub-millisecond validation latency.
3. **Zero-Network Determinism by Default**: Core validation must remain fast, reproducible, and offline-capable; remote lookups (such as `--tx remote`) are strictly opt-in and bounded.
4. **Verifiable HL7 Parity**: Conformance-affecting features must maintain automated equivalence against `validator_cli.jar` (`pytest -m hl7_live`) and ≥ 95% branch coverage.

---

## Horizon Overview

```mermaid
flowchart LR
    NOW["Now (High Confidence)<br/>• v1.1.0 Release & PyPI<br/>• Helm & Grafana Ops Pack<br/>• R4B/R5 HL7 Live Parity<br/>• Pooled Async Remote TX"]
    NEXT["Next (Medium Confidence)<br/>• FHIR XML (fhir+xml)<br/>• Envoy gRPC & Hot IG Reload<br/>• Medplum / Smile / MS Adapters<br/>• Local SNOMED/LOINC & Regional IGs"]
    LATER["Later (Exploratory)<br/>• FHIR R6 Readiness<br/>• Official GitHub Action<br/>• VS Code / LSP Extension<br/>• Spark / Kafka / dbt Connectors"]
    NOW --> NEXT --> LATER
```

---

## Now (Committed & In-Flight)

### 1. Distribution, `v1.1.0` Release & Production Operations
- **Problem**: Enterprise observability (`OBS-1`/`OBS-2`/`OBS-3`) is complete on `main`, and container images publish to GHCR, but operators still lack a public PyPI release, a parameterized Helm chart, and turnkey observability dashboards/alerts for production Kubernetes clusters.
- **Target Outcome**: Teams can install `fhirlance` from PyPI in one command and deploy a production-hardened sidecar or gateway with pre-built dashboards and SLO alerts in minutes.
- **Key Deliverables**:
  - Tag and publish **`v1.1.0`** bundling PHI-free structured audit logging, Prometheus `/metrics`, optional OpenTelemetry tracing (`fhirlance[otel]`), SHA-256 `X-FHIRlance-IG-Digest` provenance, and split `/livez` + `/readyz` probes.
  - Enable automated **PyPI Trusted Publishing** (`pip install fhirlance`) alongside multi-arch GHCR OCI images.
  - Publish an official **Helm chart** (`deploy/helm/fhirlance`) with HorizontalPodAutoscaler, PodDisruptionBudget, NetworkPolicy, and non-root security context defaults.
  - Ship a turnkey **Grafana dashboard JSON** and **Prometheus alerting rules** covering validation latency, rejection rates, body-size rejections, and remote TX latency/errors.

### 2. Multi-Version Conformance Depth (R4B & R5 Parity)
- **Problem**: R4B (`141` resources) and R5 (`158` resources) schema bundles are shipped and unit-tested, but live `validator_cli.jar` equivalence (`pytest -m hl7_live`) currently targets R4 (`4.0.1`) only, and precompiled R5 IG coverage is minimal.
- **Target Outcome**: R4B and R5 carry the same automated HL7 parity guarantee as R4, with zero unexplained equivalence mismatches.
- **Key Deliverables**:
  - Extend `pytest -m hl7_live` and the `hl7-equivalence` CI job (`.github/workflows/ci.yml`) to run live parity suites against **`-version 4.3.0` (R4B)** and **`-version 5.0.0` (R5)**.
  - Expand R5-specific invariant coverage and precompiled R5 core/community profiles.

### 3. Resilient Remote Terminology Pooling in `fhirlance serve`
- **Problem**: Under `--tx remote`, unpooled `urllib.request` `$validate-code` calls offloaded to the default thread pool (without concurrency caps or a circuit breaker) can saturate worker threads when an upstream terminology server degrades or experiences tail-latency spikes.
- **Target Outcome**: Degraded external terminology servers are isolated via bounded pools and circuit breakers without impacting local validation throughput or health probes.
- **Key Deliverables**:
  - Non-blocking, connection-pooled remote TX client with configurable timeouts, concurrency caps, and circuit-breaker fallback semantics in `fhirlance serve`.
  - Expanded Prometheus telemetry for pool saturation, circuit-breaker state transitions, and upstream timeouts.

---

## Next (Validated Priorities)

### 4. FHIR XML Support (`application/fhir+xml`)
- **Problem**: While JSON dominates modern APIs, legacy EHR interfaces, national HIE gateways, and regulatory submissions still transmit FHIR XML payloads and expect XML `OperationOutcome` responses.
- **Target Outcome**: FHIRlance validates `application/fhir+xml` inputs with the same structural, profile, and terminology fidelity as JSON—without regressing the JSON hot path.
- **Key Deliverables**:
  - High-speed XML-to-FHIR deserialization preserving primitive extensions, `xhtml` narrative handling, and accurate error location reporting.
  - `Content-Type` / `Accept` negotiation for `application/fhir+xml` in `fhirlance serve` (`/$validate`, `/filter`) and XML `OperationOutcome` CLI output.

### 5. Expanded Server, Gateway & Sidecar Ecosystem
- **Problem**: Teams running Envoy service meshes, multi-tenant gateways, or non-HAPI FHIR servers want lower-overhead gRPC authorization, zero-downtime IG updates, and reference adapters for their runtime.
- **Target Outcome**: Operators can integrate FHIRlance into any major open-source or cloud FHIR stack and roll IG updates without dropping traffic.
- **Key Deliverables**:
  - **Envoy gRPC `ext_authz` (v3)** transport alongside the existing HTTP/UDS `/filter` interface.
  - **Hot-reloadable IG packages** (atomic immutable registry swap via `SIGHUP` or admin reload hook, updating `X-FHIRlance-IG-Digest` atomically).
  - Reference integration adapters and deployment guides for **Medplum** (Express middleware), **Microsoft FHIR Server / Azure Health Data Services** (gateway/proxy), and **Smile CDR** (interceptor).

### 6. Terminology & Regional IG Ecosystem
- **Problem**: Organizations validating against SNOMED CT, LOINC, or national/provincial IGs outside the initial 5 precompiled packs either depend on a remote TX server or load `.tgz` packages at startup.
- **Target Outcome**: Offline terminology coverage extends to large clinical code systems via optional local index packs, and regional communities can adopt pre-validated IG bundles with minimal setup.
- **Key Deliverables**:
  - Tooling and schema format for **optional local SQLite/RF2 terminology packs** (SNOMED CT, LOINC, and provincial code systems) plus documented Snowstorm/Ontoserver co-located sidecar patterns.
  - Expanded precompiled or one-command installable regional IG bundles (e.g., **UK Core**, **AU Core**, **Da Vinci / CARIN BB**, **EU IPS**, and Canadian provincial IGs).

---

## Later (Exploratory & Longer-Term)

### 7. FHIR R6 Readiness
- **Problem**: HL7 FHIR R6 is progressing through ballot cycles toward normative release, introducing new resource types, updated datatypes, and revised invariants.
- **Target Outcome**: Early adopters can validate R6 ballot and release payloads using the same lazy versioned package architecture (`fhirlance.r6` / `--fhir-version r6`).
- **Key Deliverables**:
  - Add an `r6` `VersionTarget` to [`scripts/generate_models.py`](../scripts/generate_models.py) once R6 schemas stabilize, tracking ballot changes without impacting R4/R4B/R5 bundles.

### 8. Developer & Data Pipeline Integrations
- **Problem**: Validation is often needed earlier in the developer loop (PR checks, local authoring) and directly inside large-scale analytical pipelines (lakehouses and event streams).
- **Target Outcome**: FHIRlance becomes a drop-in quality gate across CI/CD, IDEs, and clinical data-engineering stacks.
- **Key Deliverables**:
  - **Official GitHub Action** (`damsonaldson/fhirlance-action`) with first-class SARIF upload to GitHub Code Scanning.
  - **VS Code Extension / Language Server (LSP)** for inline FHIR JSON/XML diagnostics, profile switching, and quick-fix hints.
  - **Data-engineering connectors** for **Apache Spark / PySpark** UDFs, **Kafka** stream validation consumers, and **dbt / DuckDB** clinical lakehouse workflows.

---

## Explicitly Out of Scope / Intentionally Deferred

Being clear about what we are **not** building keeps FHIRlance fast, maintainable, and focused:

| Candidate | Status | Rationale & Revisit Trigger |
| :--- | :---: | :--- |
| **Native Rust C-ABI (`libfhirlance`) + Java Panama FFI** | Deferred | At ~128 µs/resource (~7,800 res/s per core), Python + `pydantic-core` already outpaces downstream FHIR database writes and search indexing. Avoids a two-language maintenance tax and cross-platform native wheel complexity. *Revisit only if a deployment strictly requires zero-sidecar in-process JVM embedding.* |
| **Outbound HTTP(S) External Reference Scraping** | Out of Scope | Resolving arbitrary external URLs over the network introduces latency, flakiness, and SSRF risk. FHIRlance intentionally bounds reference resolution to `#contained` and `Bundle.entry[].fullUrl`. |
| **FHIR Mapping Language (`$transform`) Runtime** | Out of Scope | FHIRlance validates `StructureMap` resources structurally, but executing arbitrary ETL/mapping scripts is a separate responsibility better served by dedicated transformation engines. |
| **Analytical / CQM FHIRPath Functions** | Out of Scope | Non-conformance functions (e.g., `aggregate()`, CQM statistical/math vectors) do not appear in `ElementDefinition.constraint` rules and are omitted to keep the zero-`exec` AST evaluator lean. |
| **FHIR DSTU2 / STU3 Legacy Support** | Out of Scope | Active production and regulatory footprint is concentrated on R4, R4B, R5, and upcoming R6. |

---

## How to Influence This Roadmap

This roadmap is reviewed and updated with each minor release. Priorities shift based on real-world clinical deployment needs and community feedback:

- **Request or upvote a capability**: Open an issue on [GitHub Issues](https://github.com/damsonaldson/FHIRlance/issues) describing the FHIR IG, deployment topology, or conformance gap you are hitting.
- **Contribute an adapter or IG test corpus**: See [`docs/architecture.md`](architecture.md) and [`AGENTS.md`](../AGENTS.md) for local quality-gate requirements.

---

## License
Copyright (c) 2026 **Brightwood Consulting Group Limited**. Licensed under **[PolyForm Noncommercial License 1.0.0](../LICENSE)** (`PolyForm-Noncommercial-1.0.0`; see [NOTICE](../NOTICE)).
