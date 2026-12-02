# Envoy `ext_authz` Perimeter Validation Filter

[`envoy.yaml`](envoy.yaml) configures **Envoy Proxy** as a zero-code perimeter validation gateway in front of any FHIR R4 server (HAPI FHIR, Smile CDR, Medplum, IBM/LinuxForHealth, Microsoft FHIR Server, or managed cloud FHIR stores such as AWS HealthLake, Google Cloud Healthcare API, and Azure Health Data Services).

## How It Works
1. Envoy buffers incoming write request bodies up to `16 MiB` (`with_request_body.max_request_bytes: 16777216`) and forwards the request to `fhirlance serve` over the co-located Unix Domain Socket (`/run/fhirlance.sock`) using **`/filter` prefix mode** (`path_prefix: "/filter"`).
2. Read/metadata verbs (`GET`, `HEAD`, `OPTIONS`, `DELETE`) pass through `/filter/*` with `HTTP 200 OK` (empty body), satisfying Envoy HTTP `ext_authz`'s allow contract.
3. Write verbs (`POST`, `PUT`) are validated by FHIRlance in `< 0.3 ms`:
   - **Valid**: `fhirlance serve` returns `HTTP 200 OK` (empty body) on `/filter/*` and Envoy forwards the original request to the upstream `fhir_server` cluster.
   - **Invalid**: `fhirlance serve` returns `HTTP 422 Unprocessable Entity` with `Content-Type: application/fhir+json; charset=utf-8` (preserved via `authorization_response.allowed_client_headers`) and a FHIR R4 `OperationOutcome` JSON body, which Envoy returns directly to the client without touching the upstream FHIR server.
   - **Sidecar Unavailable**: `failure_mode_allow: false` + `status_on_error: ServiceUnavailable` enforces a **fail-closed `HTTP 503`** policy by default.
4. Incoming `X-FHIR-Profile` headers and `?profile=` query parameters are forwarded to `fhirlance serve` for gateway-enforced Implementation Guide validation.

## Quick Start
- **Docker Compose**: See [`deploy/docker-compose.yml`](../../deploy/docker-compose.yml) to run Envoy + `fhirlance serve` + HAPI FHIR locally.
- **Kubernetes**: See [`deploy/kubernetes/deployment-envoy-gateway.yaml`](../../deploy/kubernetes/deployment-envoy-gateway.yaml) for a co-located Envoy + `fhirlance serve` Deployment and Service manifest.
