# FHIRlance Observability, Auditability & PHI-Free Telemetry

This document is the technical reference for **`fhirlance serve` observability** ([`src/fhirlance/observability.py`](../src/fhirlance/observability.py) and [`src/fhirlance/server.py`](../src/fhirlance/server.py)): PHI-free structured JSON audit logging, W3C `traceparent` / `X-Request-Id` correlation, Prometheus `/metrics`, optional OpenTelemetry OTLP tracing, deterministic SHA-256 IG provenance, and split Kubernetes `/livez` + `/readyz` probes.

For other topics, see:
- **[CLI & Python API Reference](usage.md)**
- **[Package Architecture & Development Reference](architecture.md)**
- **[Terminology Validation Engine & TX Reference](terminology.md)**
- **[Proof of Functional Equivalence & Test Suite](equivalence-and-testing.md)**
- **[Build & CI/CD Architecture](ci-and-build.md)**
- **[Architecture & Product Roadmap](roadmap.md)**

---

## 1. PHI Boundary Architecture

FHIRlance enforces a strict architectural separation between **authenticated clinical responses** and **operational telemetry egress**:

- **Clinical Caller Path (TLS)**: `OperationOutcome` responses returned to submitting EMRs, HIEs, and FHIR servers retain **full, unredacted `issue[].diagnostics`** so clinical integration teams can remediate invalid payloads.
- **Telemetry Egress Path (Logs, Metrics, Traces)**: Stdout audit logs (e.g. Azure Monitor / Log Analytics Workspace / Sentinel, Datadog, Splunk), Prometheus `/metrics`, and OpenTelemetry spans enforce a **strict allowlist schema** that structurally prevents PHI/PII from ever leaving the clinical boundary.

```mermaid
flowchart LR
    Client["EMR / HIE / Envoy / HAPI<br/>(TLS / UDS)"] --> App["fhirlance serve<br/>(FHIRLanceASGIApp)"]
    App -->|"Unredacted OperationOutcome<br/>+ Provenance Headers"| Client
    App -->|"Strict 21-Field Allowlist<br/>(Zero PHI)"| Logs["stdout JSON / Text Logs<br/>(LAW / Sentinel / SIEM)"]
    App -->|"Low-Cardinality Counters<br/>& Histograms (Zero PHI)"| Prom["GET /metrics<br/>(Prometheus Scrape)"]
    App -->|"Allowlisted Span Attributes<br/>+ traceparent (Zero PHI)"| OTel["OTLP/HTTP Exporter<br/>(Optional fhirlance[otel])"]
```

### Explicitly Forbidden in All Telemetry Surfaces
- Raw HTTP request or response bodies.
- `OperationOutcome.issue[].diagnostics` strings.
- `resource.id` (may contain HCN, MRN, or provincial identifiers).
- `Coding.display` or primitive literal values.
- Untrusted `extra_forbidden` JSON leaf keys (stripped to parent structural path only).
- Untrusted client-supplied `meta.profile` / `X-FHIR-Profile` URLs (non-loaded URLs are replaced with `"<unknown>"`).
- Raw exception messages (`json.JSONDecodeError`, `UnicodeDecodeError`, etc.) that may quote input payloads.
- Raw request URL paths (normalized to low-cardinality route templates: `/filter`, `/filter/*`, `/$validate`, `/{resourceType}/$validate`).

---

## 2. Structured PHI-Free Audit Logging (`OBS-1`)

### CLI & Container Configuration

```bash
# JSON audit logs (recommended for containers / Azure Monitor / SIEM)
fhirlance serve --host 0.0.0.0 --port 8080 --log-format json

# Human-readable PHI-free single-line text logs (default for local CLI dev)
fhirlance serve --host 127.0.0.1 --port 8080 --log-format text
```

- **Environment Variable**: `FHIRLANCE_LOG_FORMAT` (`json` or `text`). The official [`Dockerfile`](../Dockerfile) sets `ENV FHIRLANCE_LOG_FORMAT="json"`, so containers default to JSON logs even when Kubernetes overrides `args`.
- **No Duplicate Access Logs**: `run_server` launches `uvicorn` with `access_log=False` so raw uvicorn access logs (unstructured, unredacted paths) are never emitted alongside FHIRlance audit records.

### Strict 21-Field Allowlist Schema (`AuditLogRecord`)

Every validation (`event="validation_completed"`) and pre-validation rejection (`event="request_rejected"`) writes a single-line record containing **only** these 21 fields:

| Field | Type | Description & Sanitization Guarantee |
| :--- | :--- | :--- |
| `timestamp` | `string` | UTC ISO-8601 timestamp with millisecond precision (`...Z`). |
| `level` | `string` | `INFO` (pass) or `WARNING` (validation failure or 4xx rejection). |
| `event` | `string` | `validation_completed` or `request_rejected`. |
| `trace_id` | `string` | 32-hex W3C trace ID (propagated from valid `traceparent`, synced with active OTel span, or generated). |
| `span_id` | `string` | 16-hex W3C span ID for this validation request (synced with active OTel span when enabled). |
| `request_id` | `string` | Validated incoming `X-Request-Id` (`^[A-Za-z0-9._:/-]{1,128}\Z`) or generated UUIDv4. |
| `http_method` | `string` | Uppercase HTTP verb (`POST`, `PUT`, `GET`, etc.). |
| `route` | `string` | Normalized route template (`/filter`, `/filter/*`, `/$validate`, `/{resourceType}/$validate`). |
| `http_status` | `int` | HTTP response status code (`200`, `204`, `400`, `405`, `413`, `422`). |
| `resource_type` | `string \| null` | Allowlisted against known FHIR R4/R4B/R5 `FHIR_RESOURCE_TYPES`, else `"unknown"` (or `null` on pre-parse rejection). |
| `profile_urls` | `list[str]` | Deduplicated canonical URLs matched against loaded `compiled_profiles`; unknown client URLs are logged as `"<unknown>"`. |
| `ig_digest` | `string` | 64-hex deterministic SHA-256 digest of active FHIR version, IG sources, and compiled rules. |
| `tx_mode` | `string` | Terminology mode: `local`, `remote`, or `off`. |
| `tx_cache_status` | `string` | Highest-cost TX layer hit during the request: `remote`, `l2_hit`, `l1_hit`, `local_only`, or `none`. |
| `outcome` | `string` | `pass`, `fail`, or `error`. |
| `error_count` | `int` | Number of validation errors (or `1` on pre-validation rejection). |
| `warning_count` | `int` | Number of validation warnings. |
| `issue_codes` | `list[str]` | Sorted unique FHIR `IssueType` codes (e.g. `["code-invalid", "structure"]`). |
| `rule_ids` | `list[str]` | Sorted unique low-cardinality rule IDs (`structural`, `profile`, `terminology`, `must-support`, `ext-1`, or anchored `Invariant[key]` such as `dom-6`, `pat-1`). |
| `fhirpath_locations` | `list[str]` | Sorted unique structural element paths (`^[A-Za-z][A-Za-z0-9_]*(\[\d+\])?(\.[A-Za-z][A-Za-z0-9_]*(\[\d+\])?)*\Z`); untrusted `extra_forbidden` leaf keys are stripped. |
| `latency_ms` | `float` | Request validation latency in milliseconds (rounded to 3 decimal places). |

#### Example JSON Audit Log Record

```json
{"timestamp":"2026-12-09T12:30:00.123Z","level":"WARNING","event":"validation_completed","trace_id":"4bf92f3577b34da6a3ce929d0e0e4736","span_id":"a1b2c3d4e5f60708","request_id":"req-ontario-hie-001","http_method":"POST","route":"/filter","http_status":422,"resource_type":"Patient","profile_urls":["http://hl7.org/fhir/us/core/StructureDefinition/us-core-patient"],"ig_digest":"e15df5698272b97e69ebe242928db025fa3d07e90a6368f9fdd242c6932592a3","tx_mode":"local","tx_cache_status":"local_only","outcome":"fail","error_count":1,"warning_count":0,"issue_codes":["structure"],"rule_ids":["structural"],"fhirpath_locations":["Patient.gender"],"latency_ms":0.184}
```

### Correlation Header Propagation (`traceparent` & `X-Request-Id`)

- **W3C `traceparent`**: Parsed strictly against `00-<32-hex>-<16-hex>-<2-hex>` (rejecting version `ff`, all-zero `trace_id`, or all-zero `span_id`). Valid incoming `trace_id` and `flags` are preserved with a fresh server `span_id` (or synced to the active OpenTelemetry span) and echoed in the response `traceparent` header.
- **`X-Request-Id`**: Validated against `^[A-Za-z0-9._:/-]{1,128}\Z` to prevent header injection and log forging; absent or unsafe values are replaced with a freshly generated UUIDv4.

---

## 3. Prometheus `/metrics` (`OBS-2`)

`GET /metrics` and `HEAD /metrics` serve Prometheus text exposition format (`text/plain; version=0.0.4; charset=utf-8`) from a zero-dependency, thread-safe in-process `MetricsRegistry` with sub-millisecond (`< 2 ms`) scrape latency.

### Metric Catalog

| Metric Name | Type | Labels | Description |
| :--- | :--- | :--- | :--- |
| `fhirlance_validations_total` | Counter | `endpoint`, `resource_type`, `outcome`, `http_status` | Total validation and passthrough requests (`endpoint`: `filter`, `validate`, `type_validate`; `outcome`: `pass`, `fail`, `passthrough`). |
| `fhirlance_validation_duration_seconds` | Histogram | `endpoint`, `resource_type` | End-to-end validation latency in seconds (buckets: `0.1ms` to `5s` + `+Inf`). |
| `fhirlance_validation_issues_total` | Counter | `severity`, `issue_code`, `rule_id` | Total validation issues and warnings by severity (`error`, `warning`), FHIR `IssueType`, and rule ID. |
| `fhirlance_tx_lookups_total` | Counter | `layer`, `result` | Terminology lookups by layer (`local`, `l1`, `l2`, `remote`) and result (`valid`, `invalid`, `error`, `timeout`). |
| `fhirlance_tx_remote_duration_seconds` | Histogram | `status` | Remote terminology server HTTP call duration in seconds (`status`: `valid`, `invalid`, `error`, `timeout`; buckets: `5ms` to `10s` + `+Inf`). |
| `fhirlance_body_rejected_total` | Counter | `reason` | Pre-validation HTTP rejections (`too_large`, `malformed_json`, `unsupported_method`). |

> [!NOTE]
> **Multi-Worker Scraping**: Because `MetricsRegistry` is stored in-process, run `--workers 1` per container and scale horizontally via Kubernetes replicas when scraping `/metrics` with Prometheus or Azure Monitor Managed Prometheus so counters remain monotonic per scrape target.

### Example PromQL Queries

```promql
# Validation throughput (requests/sec) by resource type and outcome
sum by (resource_type, outcome) (rate(fhirlance_validations_total[5m]))

# p99 validation latency by resource type (milliseconds)
histogram_quantile(0.99, sum by (le, resource_type) (rate(fhirlance_validation_duration_seconds_bucket[5m]))) * 1000

# Top rejecting rules over the last 15 minutes
topk(10, sum by (rule_id, issue_code) (increase(fhirlance_validation_issues_total{severity="error"}[15m])))

# Remote TX cache hit ratio (L1 + L2 vs. total remote-eligible lookups)
sum(rate(fhirlance_tx_lookups_total{layer=~"l1|l2"}[5m]))
/
clamp_min(sum(rate(fhirlance_tx_lookups_total{layer=~"l1|l2|remote"}[5m])), 1e-9)
```

---

## 4. OpenTelemetry Distributed Tracing (`OBS-2`)

OpenTelemetry support is strictly opt-in via the `otel` extra so core and `fhirlance[serve]` deployments incur zero extra dependencies or startup overhead when tracing is disabled.

```bash
pip install "fhirlance[serve,otel]"

# Configure via CLI flag or standard OTel environment variables
export OTEL_SERVICE_NAME="fhirlance-validator"
fhirlance serve --host 0.0.0.0 --port 8080 --otel-endpoint http://otel-collector:4318/v1/traces
```

- **Parent-Child Span Linking**: Incoming valid W3C `traceparent` headers (e.g. from Envoy `ext_authz` or HAPI FHIR) are extracted as parent context for the server span (`fhirlance.filter`, `fhirlance.validate`, or `fhirlance.type_validate`).
- **Remote TX Child Spans**: When `--tx remote` (or a remote TX URL) performs an uncached remote `$validate-code` lookup, a child span `fhirlance.tx.remote_validate` is recorded with PHI-free attributes (`fhirlance.tx.layer`, `fhirlance.tx.server`, `fhirlance.tx.result` — never `code` or `display`).
- **Log-to-Trace Correlation**: When an OTel span is active, its `trace_id` and `span_id` are synchronized into both the structured `AuditLogRecord` and the HTTP response `traceparent` header.
- **Graceful Shutdown**: On ASGI `lifespan.shutdown`, `OTelTracerAdapter.shutdown()` flushes pending spans in the `BatchSpanProcessor`.
- **Fail-Fast Validation**: Passing `--otel-endpoint` without `fhirlance[otel]` installed raises a clear startup error immediately (including before spawning multi-worker processes).

---

## 5. Deterministic Provenance & Split Health Probes (`OBS-3`)

### Deterministic `ig_digest` & Provenance Response Headers

At startup, `FHIRLanceASGIApp` computes a deterministic 64-hex SHA-256 `ig_digest` (`compute_ig_digest`) over:
- The effective FHIR version (`r4`, `r4b`, `r5`).
- Sorted `--ig` source identifiers.
- Canonicalized contents of every compiled `CompiledProfile` and `CompiledExtension` rule set (so any change to a cardinality, fixed value, slice, ValueSet binding, or invariant produces a new digest).

Every response from `/filter`, `/filter/*`, `/$validate`, and `/{resourceType}/$validate` includes:

| Header | Example Value |
| :--- | :--- |
| `X-FHIRlance-Version` | `1.0.0` |
| `X-FHIRlance-IG-Digest` | `e15df5698272b97e69ebe242928db025fa3d07e90a6368f9fdd242c6932592a3` |
| `X-FHIRlance-TX-Mode` | `local` |
| `X-Request-Id` | `72cb78b2-0db1-43c8-8532-c07e9eec36d0` |
| `traceparent` | `00-4bf92f3577b34da6a3ce929d0e0e4736-a1b2c3d4e5f60708-01` |

### Optional `OperationOutcome` Provenance Extension

Pass `--include-provenance-extension` to attach a self-validating FHIR complex `extension` to returned `OperationOutcome` payloads (`/$validate`, `/{resourceType}/$validate`, and `/filter` `422` responses):

```json
{
  "url": "https://fhirlance.dev/fhir/StructureDefinition/validation-provenance",
  "extension": [
    { "url": "version", "valueString": "1.0.0" },
    { "url": "fhirVersion", "valueCode": "r4" },
    { "url": "igDigest", "valueString": "e15df5698272b97e69ebe242928db025fa3d07e90a6368f9fdd242c6932592a3" },
    { "url": "txMode", "valueCode": "local" },
    { "url": "requestId", "valueString": "72cb78b2-0db1-43c8-8532-c07e9eec36d0" }
  ]
}
```

### Split `/livez` & `/readyz` Probes

| Endpoint | Methods | Behavior |
| :--- | :--- | :--- |
| `/livez` | `GET`, `HEAD` | Lightweight liveness check (`200 OK`: `{"status": "alive", "version": "1.0.0"}`). |
| `/readyz` | `GET`, `HEAD` | Readiness check returning `200 OK` (`status: "ready"`, `fhir_version`, `ig_digest`, loaded counts, `tx_mode`) once IGs are compiled, and flipping to `503 Service Unavailable` (`status: "not_ready"`) upon `lifespan.shutdown` for zero-downtime draining. |
| `/healthz` | `GET`, `HEAD` | Backward-compatible health alias (`status: "ok"`, `ig_digest`, loaded counts, `tx_mode`). |
| `/igs` | `GET`, `HEAD` | Active IG sources, `ig_digest`, loaded profile URLs, extension count, and terminology table counts. |

---

## 6. Automated PHI Leakage & Observability Test Suite

[`tests/test_observability.py`](../tests/test_observability.py) verifies all observability guarantees on every CI run:
- **End-to-end PHI boundary test**: Submits an invalid `Patient` containing synthetic PHI tokens (Ontario HCN, DOB, patient name, spoofed `Invariant[<HCN>]` value, `extra_<HCN>` / `extra_<name>` forbidden keys, untrusted `meta.profile` URL with HCN, `Coding.display`, and malformed JSON with PHI) and asserts:
  - `OperationOutcome.issue[].diagnostics` **retains** the offending details for caller remediation.
  - Structured stdout JSON logs, Prometheus `/metrics`, and OpenTelemetry span attributes contain **zero** occurrences of any PHI token.
- **Correlation, metrics, TX layers, OTel SDK, provenance & probes**: Tests W3C `traceparent` & `X-Request-Id` propagation/sanitization, all 6 Prometheus metrics (`< 2 ms` render), L1/L2/remote TX telemetry + OTel child spans, `compute_ig_digest` rule-mutation sensitivity, self-validating `OperationOutcome` provenance extension, and `/livez` / `/readyz` (`503` on shutdown).

---

## License
Copyright (c) 2026 **Brightwood Consulting Group Limited**. Licensed under **[PolyForm Noncommercial License 1.0.0](../LICENSE)** (`PolyForm-Noncommercial-1.0.0`; see [NOTICE](../NOTICE)).
