# nexaretail-DevSecOps-pipeline-
# NexaRetail DevSecOps Pipeline Modernization

Phase 2 implementation: FastAPI application and production-oriented container.

## Requirements

- Python 3.12
- uv 0.13.17 (or a compatible uv release)

## Run locally

Generate the lockfile once with the project Python version, then install the locked dependencies:

```bash
uv lock --python 3.12
uv sync
uv run uvicorn app.main:app --reload
```

Open `http://127.0.0.1:8000/docs` for the API schema.

## Endpoints

- `GET /health` — process health check.
- `GET /info` — non-sensitive application metadata.
- `POST /api/v1/validate` — validates a sample customer payload.

Example request:

```bash
curl -X POST http://127.0.0.1:8000/api/v1/validate \
  -H 'Content-Type: application/json' \
  -d '{"customer_id":"customer_123","quantity":4}'
```

## Tests and static checks

```bash
uv run pytest
uv run ruff check .
uv run ruff format --check .
uv run mypy app
```

## Build and run the container

For a release build, resolve and supply the approved Python base-image digest:

```bash
docker build \
  --build-arg PYTHON_BASE_IMAGE='python:3.12-slim-bookworm@sha256:<verified-digest>' \
  -t nexaretail-api:local .

docker run --rm -p 8000:8000 nexaretail-api:local
```

The Dockerfile has separate builder and runtime stages. The final stage receives only
production dependencies and application source, and runs as UID 10001.

## Configuration

Copy `.env.example` to `.env` for local development and adjust values as needed.
Invalid configuration values cause application startup to fail rather than silently
falling back to unsafe defaults. Do not commit real secrets or local `.env` files.

## Scope boundary

GitHub Actions, security scanning, image publishing, SBOM generation and attestations
are intentionally deferred to the next implementation milestone.
