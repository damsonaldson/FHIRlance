"""Verification tests for Tier 3 integrations, container manifests, and version sync."""

from __future__ import annotations

import re
from pathlib import Path

import fhirlance
from fhirlance.formatters import dataset_to_sarif
from fhirlance.server import _VERSION as SERVER_VERSION

REPO_ROOT = Path(__file__).resolve().parents[1]


def test_version_consistency_across_package_and_manifests() -> None:
    pyproject_text = (REPO_ROOT / "pyproject.toml").read_text(encoding="utf-8")
    match = re.search(r'^version\s*=\s*"([^"]+)"', pyproject_text, re.MULTILINE)
    assert match is not None
    expected = match.group(1)

    assert expected == "0.4.0"
    assert fhirlance.__version__ == expected
    assert expected == SERVER_VERSION

    sarif = dataset_to_sarif({"issues": {}})
    assert sarif["runs"][0]["tool"]["driver"]["version"] == expected

    for manifest in (
        REPO_ROOT / "deploy/kubernetes/pod-hapi-sidecar.yaml",
        REPO_ROOT / "deploy/kubernetes/deployment-envoy-gateway.yaml",
    ):
        text = manifest.read_text(encoding="utf-8")
        assert f"ghcr.io/damsonaldson/fhirlance:{expected}" in text


def test_hapi_raw_byte_interceptor_contract() -> None:
    java_path = REPO_ROOT / "integrations/hapi-fhir/FhirLanceRawByteInterceptor.java"
    src = java_path.read_text(encoding="utf-8")

    assert "@Interceptor" in src
    assert "Pointcut.SERVER_INCOMING_REQUEST_POST_PROCESSED" in src
    assert "UnixDomainSocketAddress" in src
    assert "StandardProtocolFamily.UNIX" in src
    assert "requestDetails.loadRequestContents()" in src
    assert "POST /filter HTTP/1.0" in src
    assert '"/run/fhirlance.sock"' in src
    assert '"FHIRLANCE_FAIL_CLOSED"' in src
    assert 'new UnprocessableEntityException("FHIRlance validation failed", outcome)' in src
    assert 'new InvalidRequestException("Invalid FHIR JSON request payload", outcome)' in src
    assert 'requestDetails.getHeaders("X-FHIR-Profile")' in src
    assert "OperationOutcome" in src
    assert "503" in src


def test_envoy_ext_authz_config_contract() -> None:
    envoy_path = REPO_ROOT / "integrations/envoy/envoy.yaml"
    cfg = envoy_path.read_text(encoding="utf-8")

    assert "envoy.filters.http.ext_authz" in cfg
    assert 'path_prefix: "/filter"' in cfg
    assert "path: /run/fhirlance.sock" in cfg
    assert "failure_mode_allow: false" in cfg
    assert "ServiceUnavailable" in cfg
    assert "authorization_response:" in cfg
    assert "allowed_client_headers:" in cfg


def test_envoy_standalone_and_k8s_configmap_are_in_sync() -> None:
    standalone = (REPO_ROOT / "integrations/envoy/envoy.yaml").read_text(encoding="utf-8")
    k8s_manifest = (REPO_ROOT / "deploy/kubernetes/deployment-envoy-gateway.yaml").read_text(
        encoding="utf-8"
    )
    marker = "  envoy.yaml: |\n"
    start = k8s_manifest.index(marker) + len(marker)
    end = k8s_manifest.index("\n---\n", start)
    embedded_lines = [
        line[4:] if line.startswith("    ") else line
        for line in k8s_manifest[start:end].splitlines()
    ]
    standalone_nonempty = [line for line in standalone.splitlines() if line.strip()]
    embedded_nonempty = [line for line in embedded_lines if line.strip()]
    assert embedded_nonempty == standalone_nonempty


def test_dockerfile_and_dockerignore_contract() -> None:
    dockerfile = (REPO_ROOT / "Dockerfile").read_text(encoding="utf-8")
    dockerignore = (REPO_ROOT / ".dockerignore").read_text(encoding="utf-8")

    assert 'pip install ".[serve]"' in dockerfile
    assert "USER 10001:10001" in dockerfile
    assert 'ENTRYPOINT ["fhirlance"]' in dockerfile
    assert "EXPOSE 8080" in dockerfile
    assert "PolyForm-Noncommercial-1.0.0" in dockerfile
    assert ".venv" in dockerignore
    assert "tests" in dockerignore


def test_compose_and_kubernetes_manifests_contract() -> None:
    compose = (REPO_ROOT / "deploy/docker-compose.yml").read_text(encoding="utf-8")
    assert "/run/fhirlance.sock" in compose
    assert "envoyproxy/envoy" in compose
    assert "../integrations/envoy/envoy.yaml:/etc/envoy/envoy.yaml:ro" in compose

    pod = (REPO_ROOT / "deploy/kubernetes/pod-hapi-sidecar.yaml").read_text(encoding="utf-8")
    assert "kind: Pod" in pod
    assert "FHIRLANCE_UDS_PATH" in pod
    assert "FHIRLANCE_FAIL_CLOSED" in pod
    assert "/run/fhirlance.sock" in pod

    deploy = (REPO_ROOT / "deploy/kubernetes/deployment-envoy-gateway.yaml").read_text(
        encoding="utf-8"
    )
    assert "kind: ConfigMap" in deploy
    assert "kind: Deployment" in deploy
    assert "kind: Service" in deploy
    assert 'path_prefix: "/filter"' in deploy
    assert "/run/fhirlance.sock" in deploy


def test_release_workflow_ghcr_job_is_cleanly_gated() -> None:
    workflow = (REPO_ROOT / ".github/workflows/release.yml").read_text(encoding="utf-8")

    assert "publish-ghcr:" in workflow
    assert "vars.ENABLE_GHCR_PUBLISH == 'true'" in workflow
    assert "packages: write" in workflow
    assert "docker/build-push-action@v6" in workflow
    assert "ghcr.io/${{ github.repository }}" in workflow
