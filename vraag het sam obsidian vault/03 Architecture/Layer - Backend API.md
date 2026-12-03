---
type: layer
layer: L8
tags: [architecture, layer, api]
status: planned
updated: 2026-12-03
---
# Layer - Backend API (L8)
Up: [[Target Architecture Overview#Layers]]

## Responsibility
The **backend interfaces** (AP §1). They expose the question and admin capabilities to the test UI and, later, to intranet Sam. They also enforce **access control, input validation and error handling** (AP §4).

## Question endpoint 💡
`POST /api/v1/questions` → `{question}` → `{answer, citations[], insufficient_info, request_id}`
Details: [[TPL API Endpoint Spec]] · Flow: [[Flow - Query]]

## Admin endpoints
✅ Required capability: add, replace, delete a document (AP §3). 💡 Shape:
- `POST /api/v1/documents` (upload + metadata)
- `PUT /api/v1/documents/{id}` (new version)
- `DELETE /api/v1/documents/{id}`
- `GET /api/v1/documents` (list with version and status)
Flow: [[Flow - Document Lifecycle]]

## Cross-cutting duties
- Authentication (internal only) and admin role separation → [[Cross-Cutting - Security and Guardrails#Access control]]
- Validation: length limits, empty input, language, rate limits
- Uniform error model (💡 RFC 7807 problem+json). No stack traces or prompt contents in responses
- `request_id` correlation → [[Cross-Cutting - Observability and Cost]]

## Contract stability 💡
Version the API (`/v1`) from the start, because intranet Sam integration comes later → [[Growth and Extensibility]]

## Code map ✅ (built in YAS-37)
Code folder: `vraag het sam/src/vraaghetsam/` · run and test: [[Deployment and Docker Setup#Everyday commands]]

| What | Where |
|---|---|
| FastAPI app factory, `app` for uvicorn | `api/main.py` (`create_app()`) |
| Startup and shutdown (`lifespan`). At startup the engine is built: a missing or malformed `DATABASE_URL` stops the app at once (fail fast). A database that is down does not block startup. At shutdown the engine is released | `api/main.py` (`lifespan`), `api/dependencies.py` (`get_engine`, `release_engine`) |
| `GET /health`: `200 {"status":"ok","database":"ok"}`, or `503 {"status":"unavailable","database":"unavailable"}`. It never returns error details | `api/routes_health.py` |
| Composition root: builds the adapters and gives them to the routes with `Depends`. Tests replace them through `app.dependency_overrides` | `api/dependencies.py` |
| Settings from environment variables; `database_url` is a `SecretStr` | `config.py` |

Not built yet: the question and admin endpoints, authentication, input validation, the error model (YAS-55 to YAS-60).
Tests: `tests/unit/test_health_endpoint.py` (fakes), `tests/unit/test_wiring.py` (the real wiring, no fakes), `tests/unit/test_settings.py`, `tests/integration/test_running_api.py`.
