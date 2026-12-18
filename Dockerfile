# syntax=docker/dockerfile:1
# Supply immutable image references (tag@sha256:digest) at build time.
ARG PYTHON_IMAGE
ARG UV_IMAGE

# Keep the uv binary in a separate stage; it is not copied into the runtime image.
FROM ${UV_IMAGE} AS uv

# Build dependencies using the same pinned Python image as the runtime stage.
FROM ${PYTHON_IMAGE} AS builder

WORKDIR /app
ENV UV_COMPILE_BYTECODE=1 \
    UV_LINK_MODE=copy \
    UV_PROJECT_ENVIRONMENT=/app/.venv

COPY --from=uv /usr/local/bin/uv /usr/local/bin/uvx /bin/

# Dependency manifests first: application-source changes do not invalidate this layer.
COPY pyproject.toml uv.lock .python-version ./
RUN uv sync --locked --no-dev --no-install-project

# Minimal production runtime.
FROM ${PYTHON_IMAGE} AS runtime

# Apply current Debian security updates to runtime OS packages.
RUN apt-get update \
    && apt-get upgrade -y \
    && apt-get clean \
    && rm -rf /var/lib/apt/lists/*

ENV PATH="/app/.venv/bin:${PATH}" \
    PYTHONDONTWRITEBYTECODE=1 \
    PYTHONUNBUFFERED=1 \
    APP_ENV=production

WORKDIR /app

# Dedicated unprivileged runtime identity.
RUN groupadd --system --gid 10001 app \
    && useradd --system --uid 10001 --gid app --home-dir /app --no-create-home app

COPY --from=builder --chown=10001:10001 /app/.venv /app/.venv
COPY --chown=10001:10001 app/ ./app/

USER 10001:10001

EXPOSE 8000

HEALTHCHECK --interval=30s --timeout=3s --start-period=10s --retries=3 \
    CMD ["python", "-c", "import urllib.request; urllib.request.urlopen('http://127.0.0.1:8000/health', timeout=2)"]

CMD ["uvicorn", "app.main:app", "--host", "0.0.0.0", "--port", "8000"]
