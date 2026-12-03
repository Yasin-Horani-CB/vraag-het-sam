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
| `db` 🟡 | `pgvector/pgvector:pg17` | documents, versions, passages, vectors, answer log | 5432 | volume `pgdata` |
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
| Start everything | `docker compose up -d --build` |
| Follow the API logs | `docker compose logs -f api` |
| Run the tests in the container | `docker compose run --rm api pytest` |
| Stop (data is kept) | `docker compose down` |
| Reset the database (⚠️ deletes all data) | `docker compose down -v` |

## Rules
- **No secrets in the image or in git:** keys only through `.env` or the platform's secret store.
- **Pin versions:** base image, Postgres image, Python packages and the Claude model. This makes experiments reproducible ([[Experiment Protocol]]).
- **Health checks:** `api` exposes `GET /health`; `db` uses `pg_isready`; `api` starts only when `db` is healthy.
- **Persistent data in named volumes**, so a rebuild never deletes documents.
- **Non-root user** in the API image ([[Cross-Cutting - Security and Guardrails]]).
- Integration tests can use **Testcontainers** to start a throwaway pgvector container.

## Handover (AP §3)
An admin must be able to set up the test environment and add, replace or delete a document. With Docker this becomes: clone the repo → copy `.env.example` to `.env` and fill it in → `docker compose up -d` → use the admin endpoints ([[Flow - Document Lifecycle]]). Write this out step by step in the admin instructions (Linear YAS-34).

## Open
- ❓ Where the test and production environment will run ([[Open Questions and Gaps]] Q5)
- ❓ Docker Desktop licence at the Consumentenbond ([[ADR-005 Containerisation with Docker#Consequences]])
- ❓ Vector store: pgvector 🟡 or Chroma ([[ADR-003 Storage and Vector Search]])
