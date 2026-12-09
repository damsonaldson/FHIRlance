# syntax=docker/dockerfile:1

FROM python:3.13-slim AS builder

WORKDIR /build
RUN python -m venv /opt/venv
ENV PATH="/opt/venv/bin:$PATH" \
    PIP_NO_CACHE_DIR=1 \
    PIP_DISABLE_PIP_VERSION_CHECK=1

COPY pyproject.toml README.md LICENSE NOTICE ./
COPY src ./src

RUN pip install --upgrade pip && pip install ".[serve]"

FROM python:3.13-slim AS runtime

LABEL org.opencontainers.image.title="FHIRlance" \
      org.opencontainers.image.description="High-performance FHIR R4 structural and multi-IG profile validation daemon" \
      org.opencontainers.image.source="https://github.com/damsonaldson/FHIRlance" \
      org.opencontainers.image.licenses="PolyForm-Noncommercial-1.0.0"

ENV PATH="/opt/venv/bin:$PATH" \
    PYTHONUNBUFFERED=1 \
    PYTHONDONTWRITEBYTECODE=1 \
    HOME="/home/fhirlance" \
    FHIRLANCE_LOG_FORMAT="json"

COPY --from=builder /opt/venv /opt/venv

RUN groupadd --gid 10001 fhirlance \
    && useradd --uid 10001 --gid 10001 --create-home --shell /usr/sbin/nologin fhirlance \
    && mkdir -p /app /home/fhirlance/.cache/fhirlance/packages \
    && chown -R 10001:10001 /app /home/fhirlance \
    && chmod 1777 /run

USER 10001:10001
WORKDIR /app

EXPOSE 8080

ENTRYPOINT ["fhirlance"]
CMD ["serve", "--host", "0.0.0.0", "--port", "8080"]
