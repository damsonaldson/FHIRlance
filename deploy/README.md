# FHIRlance Container & Orchestration Manifests

Turnkey deployment manifests for running `fhirlance serve` as an OCI container, Envoy `ext_authz` perimeter filter, or co-located Kubernetes sidecar.

## 1. OCI Container (`Dockerfile`)

Build locally or pull from GitHub Container Registry (`ghcr.io/damsonaldson/fhirlance`):

```bash
# Build local image (installs .[serve])
docker build -t ghcr.io/damsonaldson/fhirlance:local .

# Run HTTP mode on localhost:8080
docker run --rm -p 8080:8080 ghcr.io/damsonaldson/fhirlance:local

# Run Unix Domain Socket mode on a shared volume
docker run --rm -v /tmp/fhirlance-run:/run \
  ghcr.io/damsonaldson/fhirlance:local \
  serve --uds /run/fhirlance.sock --workers 4
```

## 2. Docker Compose Demo (Envoy + `fhirlance serve` UDS + HAPI FHIR)

[`docker-compose.yml`](docker-compose.yml) starts an Envoy `ext_authz` gateway on port `8080` backed by a co-located `fhirlance serve` UDS sidecar (`/run/fhirlance.sock`) in front of HAPI FHIR:

```bash
docker compose -f deploy/docker-compose.yml up --build

# Invalid Patient is rejected at Envoy in < 1 ms with HTTP 422 + OperationOutcome:
curl -i -X POST http://localhost:8080/fhir/Patient \
  -H "Content-Type: application/fhir+json" \
  -d '{"resourceType":"Patient","gender":"not-a-valid-code"}'

# Valid Patient passes Envoy /filter/* (200 OK) and is forwarded to HAPI FHIR:
curl -i -X POST http://localhost:8080/fhir/Patient \
  -H "Content-Type: application/fhir+json" \
  -d '{"resourceType":"Patient","active":true,"name":[{"family":"Doe"}]}'
```

## 3. Kubernetes Manifests

- **Envoy `ext_authz` Perimeter Gateway**: [`kubernetes/deployment-envoy-gateway.yaml`](kubernetes/deployment-envoy-gateway.yaml) deploys Envoy + `fhirlance serve` sharing an in-memory `emptyDir` volume at `/run/fhirlance.sock`, forwarding valid traffic to an upstream `fhir-server` Service.
- **HAPI FHIR / Smile CDR Sidecar Pod**: [`kubernetes/pod-hapi-sidecar.yaml`](kubernetes/pod-hapi-sidecar.yaml) co-locates HAPI FHIR (configured for [`FhirLanceRawByteInterceptor.java`](../integrations/hapi-fhir/FhirLanceRawByteInterceptor.java)) with `fhirlance serve` over `/run/fhirlance.sock`.

```bash
kubectl apply -f deploy/kubernetes/deployment-envoy-gateway.yaml
kubectl apply -f deploy/kubernetes/pod-hapi-sidecar.yaml
```
