---
type: adr
id: ADR-005
status: accepted
date: 2026-12-03
tags: [decisions, adr, docker, infrastructure]
updated: 2026-12-03
---
# ADR-005 Containerisation with Docker
Up: [[Decision Log]] · Setup: [[Deployment and Docker Setup]]

## Context
- The backend is **Python + FastAPI** ([[ADR-001 Programming Language]]) and needs a database with vector search ([[ADR-003 Storage and Vector Search]], still open).
- The plan requires that **an admin can set up the test environment** and add, replace or delete a document (AP §3) → [[Goals and Acceptance Criteria#Justification and handover]].
- Experiments must be reproducible, with the same settings on every run (AP §4) → [[Experiment Protocol]].
- Where the test or production environment will run is still open ([[Open Questions and Gaps]] Q5).

## Decision ✅
Use **Docker** for the project (decided 2026-12-03 by the project owner):
- The backend runs as a **Docker image**.
- Local development and the test environment run with **Docker Compose**: the API service plus the database service.
- Configuration comes from **environment variables** (`.env`, never committed).

## Consequences
- ➕ One command (`docker compose up`) starts the whole environment. This directly supports the handover requirement.
- ➕ The same environment on every machine and in every experiment, so results are reproducible.
- ➕ Swapping the vector store (pgvector ↔ Chroma) only means swapping a Compose service.
- ➕ The image can later run on any container platform; the hosting choice stays open.
- ➖ The image is large if docling and its ML models are included (PyTorch). Use a slim base image and download models at build time.
- ➖ ❓ **Docker Desktop licence:** Docker Desktop needs a paid subscription for commercial use in larger organisations (more than 250 employees or more than $10M revenue). Check this with Consumentenbond IT. Free alternatives: Docker Engine in WSL2, Rancher Desktop, Podman Desktop.
- ➖ Secrets (Claude API key, database password) must stay out of the image and out of git.
