# syntax=docker/dockerfile:1
# Vraag het Sam API image. Stages: base (dependencies + code) -> test (adds dev tools and tests)
# -> runtime (the image that runs the API; the default target).

FROM ghcr.io/astral-sh/uv:0.13.12 AS uv

FROM python:3.12.16-slim AS base
ENV PYTHONDONTWRITEBYTECODE=1 \
    PYTHONUNBUFFERED=1 \
    UV_COMPILE_BYTECODE=1 \
    UV_LINK_MODE=copy \
    UV_PYTHON_DOWNLOADS=never \
    PATH="/app/.venv/bin:$PATH"
WORKDIR /app
COPY --from=uv /uv /usr/local/bin/uv
# Dependencies first, so this layer stays cached until uv.lock changes
COPY pyproject.toml uv.lock ./
RUN uv sync --locked --no-dev --no-install-project
COPY src ./src
RUN uv sync --locked --no-dev --no-editable
RUN useradd --create-home --uid 10001 appuser

# Integration tests: run with `docker compose --profile test run --rm --build test`
FROM base AS test
RUN uv sync --locked --no-editable
COPY tests ./tests
USER appuser
CMD ["pytest", "-m", "integration", "-p", "no:cacheprovider"]

FROM base AS runtime
RUN mkdir -p /app/data/uploads && chown -R appuser /app/data
USER appuser
EXPOSE 8000
HEALTHCHECK --interval=30s --timeout=5s --start-period=10s --retries=3 \
  CMD ["python", "-c", "import urllib.request; urllib.request.urlopen('http://localhost:8000/health', timeout=4)"]
CMD ["uvicorn", "vraaghetsam.api.main:app", "--host", "0.0.0.0", "--port", "8000"]
