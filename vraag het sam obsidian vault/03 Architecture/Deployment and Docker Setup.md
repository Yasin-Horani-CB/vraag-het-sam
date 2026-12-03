---
type: layer
tags: [architecture, docker, deployment, infrastructure]
status: planned
related: ["[[ADR-005 Containerisation with Docker]]", "[[TPL Docker Setup]]", "[[Project Diagrams]]"]
updated: 2026-12-03
---
# Deployment and Docker Setup
Up: [[Target Architecture Overview]] · Decision: [[ADR-005 Containerisation with Docker]] · Files: [[TPL Docker Setup]]

## Responsibility
How the backend and its database are packaged, configured and started: locally, in experiments and in the test environment used for the pilot and the handover.

## Containers (Docker Compose)
| Service | Image | Purpose | Port | Data |
|---|---|---|---|---|
| `api` | built from the project `Dockerfile` (Python + FastAPI + uvicorn) | the backend: all layers L1–L8 | 8000 | uploaded PDFs in volume `uploads` |
| `db` 🟡 | `pgvector/pgvector:0.8.7-pg17` (provisional, see [[ADR-003 Storage and Vector Search]]) | documents, versions, passages, vectors, answer log | 5432 (bound to `127.0.0.1` only) | volume `pgdata` |
| `test` (profile `test`) | built from the `test` stage of the `Dockerfile` | integration tests against the real `db` and `api`. Starts only on request | — | — |
| `chroma` (alternative, for E3) | `chromadb/chroma` | vector store, if Chroma is chosen or compared | 8001 | volume `chromadata` |
| test interface | ❓ served by `api` or as its own small container | pilot UI → [[Layer - Test Interface]] | — | — |

Diagram: [[Project Diagrams#8. Docker setup]]

## Configuration (environment variables)
Values come from `.env`, which is **never committed**. A committed `.env.example` lists the keys:
`ANTHROPIC_API_KEY`, `CLAUDE_MODEL`, `POSTGRES_PASSWORD`, `DATABASE_URL`, `EMBEDDING_PROVIDER`, `EMBEDDING_MODEL`, `RETRIEVAL_TOP_K`, `RETRIEVAL_SCORE_THRESHOLD`, `PROMPT_VERSION`, `INSUFFICIENT_INFO_TEXT`
These map to the config keys in [[TPL Code Scaffold - Module Layout#Config keys (both)]]. Log the values that matter for each run ([[Cross-Cutting - Observability and Cost]]).

## Everyday commands
| Goal | Command |
|---|---|
| First time | `cp .env.example .env`, then set your own `POSTGRES_PASSWORD` |
| Start everything and wait until healthy | `docker compose up -d --build --wait` |
| Check | open http://localhost:8000/health → `{"status":"ok","database":"ok"}` |
| Follow the API logs | `docker compose logs -f api` |
| Integration tests (real database and API; `--build` keeps the test image current) | `docker compose --profile test run --rm --build test` |
| Lint and unit tests | `uv run ruff check . && uv run ruff format --check . && uv run pytest` |
| Lock file still matches `pyproject.toml` | `uv lock --check` |
| Dependency audit (known vulnerabilities, all locked packages) | `uv export --locked --all-groups --no-emit-project --format requirements-txt -o /tmp/requirements.txt`, then `uv run pip-audit --strict --disable-pip --require-hashes --vulnerability-service pypi -r /tmp/requirements.txt` and the same with `--vulnerability-service osv` (PyPI also checks the locked hashes; OSV adds the GitHub advisories) |
| Stop (data is kept) | `docker compose down` |
| Reset the database (⚠️ deletes all data) | `docker compose down -v` |

All commands run from the code folder `vraag het sam/`. The real files are there: `Dockerfile` (stages `base`, `test`, `runtime`), `docker-compose.yml`, `.env.example`, `.dockerignore`. [[TPL Docker Setup]] is the template they came from.

### Lint and unit tests without a local Python
On the Consumentenbond laptop, Microsoft Defender Exploit Guard blocks new unknown `.exe` files, including the `python.exe` of a uv virtual environment (checked 2026-12-03: Defender event 1121, an IT-administrator rule). Do not work around that rule. Run lint and unit tests in a Linux container instead. Run it from the repository root:
```powershell
docker run --rm -v "${PWD}:/repo" -w "/repo/vraag het sam" `
  -e UV_PROJECT_ENVIRONMENT=/tmp/venv -e UV_LINK_MODE=copy -e GIT_CONFIG_COUNT=1 `
  -e GIT_CONFIG_KEY_0=safe.directory -e GIT_CONFIG_VALUE_0='*' python:3.12.16 `
  sh -c "pip install -q uv==0.13.12 && uv sync --locked -q && uv run ruff check --no-cache . && uv run ruff format --no-cache --check . && uv run pytest -m 'not integration' -p no:cacheprovider"
```
(The same block is in the code README.) Ask IT whether the rule can allow the project folder, if a local Python is wanted.

## Rules
- **No secrets in the image or in git:** keys only through `.env` or the platform's secret store.
- **Pin versions:** base image, Postgres image, Python packages and the Claude model. This makes experiments reproducible ([[Experiment Protocol]]).
- **Health checks:** `api` exposes `GET /health`; `db` uses `pg_isready`; `api` starts only when `db` is healthy.
- **Persistent data in named volumes**, so a rebuild never deletes documents.
- **Non-root user** in the API image ([[Cross-Cutting - Security and Guardrails]]).
- Integration tests run in the compose `test` service against the real `db` and `api` (`docker compose --profile test run --rm --build test`). Testcontainers stays an option if tests ever need their own throwaway database.

## Handover (AP §3)
An admin must be able to set up the test environment and add, replace or delete a document. With Docker this becomes: clone the repo → copy `.env.example` to `.env` and fill it in → `docker compose up -d` → use the admin endpoints ([[Flow - Document Lifecycle]]). Write this out step by step in the admin instructions (Linear YAS-34).

## Open
- ❓ Where the test and production environment will run ([[Open Questions and Gaps]] Q5)
- ❓ Docker Desktop licence at the Consumentenbond ([[ADR-005 Containerisation with Docker#Consequences]])
- ❓ Vector store: pgvector 🟡 or Chroma ([[ADR-003 Storage and Vector Search]])
