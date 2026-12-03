---
type: template
tags: [templates, docker, scaffold]
status: proposed
updated: 2026-12-03
---
# TPL Docker Setup
Up: [[Templates Index]] · Explanation: [[Deployment and Docker Setup]] · Decision: [[ADR-005 Containerisation with Docker]]

Starter files for the project root. 🟡 Pin the versions (`{{…}}`) when the project starts. Choose a Python version that all dependencies support, docling included.

> ✅ **Used in YAS-37 (2026-12-03).** The real files are in the code folder `vraag het sam/`. They differ from this template: the Dockerfile uses uv and has the stages `base`, `test` and `runtime`; compose has a `test` profile and publishes ports on `127.0.0.1` only; versions are pinned (`python:3.12.16-slim`, `uv 0.13.12`, `pgvector/pgvector:0.8.7-pg17`). Treat this note as the starting template for new projects; see [[Deployment and Docker Setup]] for the current setup.

## `Dockerfile`
```dockerfile
FROM python:{{3.12}}-slim

ENV PYTHONDONTWRITEBYTECODE=1 \
    PYTHONUNBUFFERED=1

WORKDIR /app

# Dependencies first, so this layer is cached
COPY requirements.txt .
RUN pip install --no-cache-dir -r requirements.txt

# Application code
COPY vraaghetsam/ ./vraaghetsam/

# Run as a non-root user
RUN useradd --create-home appuser && mkdir -p /app/data/uploads && chown -R appuser /app/data
USER appuser

EXPOSE 8000
HEALTHCHECK --interval=30s --timeout=5s --retries=3 \
  CMD python -c "import urllib.request; urllib.request.urlopen('http://localhost:8000/health')"
CMD ["uvicorn", "vraaghetsam.api.main:app", "--host", "0.0.0.0", "--port", "8000"]
```

## `docker-compose.yml`
```yaml
services:
  api:
    build: .
    env_file: .env
    environment:
      DATABASE_URL: postgresql+psycopg://vraaghetsam:${POSTGRES_PASSWORD}@db:5432/vraaghetsam
    ports:
      - "8000:8000"
    volumes:
      - uploads:/app/data/uploads
    depends_on:
      db:
        condition: service_healthy

  db:
    image: pgvector/pgvector:{{pg17}}
    environment:
      POSTGRES_DB: vraaghetsam
      POSTGRES_USER: vraaghetsam
      POSTGRES_PASSWORD: ${POSTGRES_PASSWORD}
    ports:
      - "5432:5432"
    volumes:
      - pgdata:/var/lib/postgresql/data
    healthcheck:
      test: ["CMD-SHELL", "pg_isready -U vraaghetsam -d vraaghetsam"]
      interval: 5s
      retries: 10

  # Alternative vector store for experiment E3. Uncomment to compare.
  # chroma:
  #   image: chromadb/chroma:{{version}}
  #   ports:
  #     - "8001:8000"
  #   volumes:
  #     - chromadata:/data   # check the data path in the image docs for your version

volumes:
  pgdata:
  uploads:
  # chromadata:
```

## `.env.example` (committed; the real `.env` is not)
```dotenv
ANTHROPIC_API_KEY=
CLAUDE_MODEL=
POSTGRES_PASSWORD=change-me
EMBEDDING_PROVIDER=
EMBEDDING_MODEL=
RETRIEVAL_TOP_K=5
RETRIEVAL_SCORE_THRESHOLD=
PROMPT_VERSION=
INSUFFICIENT_INFO_TEXT=
```

## `.dockerignore`
```
.env
.git
.venv
__pycache__/
*.pyc
data/
tests/
```

## Checklist
- [ ] `.env` is in `.gitignore` and `.dockerignore`
- [ ] All image and package versions are pinned
- [ ] `GET /health` exists in the API
- [ ] `docker compose up -d --build` works on a clean machine
- [ ] Admin instructions describe the setup step by step ([[Deployment and Docker Setup#Handover (AP §3)]])
