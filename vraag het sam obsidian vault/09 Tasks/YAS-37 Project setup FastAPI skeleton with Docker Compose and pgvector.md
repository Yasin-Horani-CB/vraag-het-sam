---
type: task
linear: YAS-37
status: done
branch: yhorani/yas-37-project-setup-fastapi-skeleton-with-docker
pr:                        # merged locally before main was protected (merge commit 6010399)
started: 2026-12-03
done: 2026-12-03
tags: [task, setup, docker, ci]
related: ["[[Implementation Plan]]", "[[Deployment and Docker Setup]]", "[[Layer - Backend API]]", "[[Layer - Storage]]"]
---
# YAS-37 Project setup: FastAPI skeleton with Docker Compose and pgvector
Up: [[Tasks Index]] · Linear: https://linear.app/vraag-het-sam/issue/YAS-37

## Resume here
> **Step:** done. Merged into `main` (`6010399`); CI run 47123297269 green; Linear Done.
> **Next action:** none. Follow-ups are under [[#Open points and follow-ups]].

## Goal
A running, tested, containerised skeleton that every later task builds on. No RAG logic yet.

## Acceptance criteria and evidence
- [x] Folder layout per the code scaffold: `tests/unit/test_layout.py`
- [x] `pyproject.toml` managed with uv, versions pinned in `uv.lock`: CI runs `uv sync --locked`
- [x] `GET /health`, which also checks the database:
  - `test_health_endpoint.py` (fakes)
  - `test_wiring.py` (real wiring: 503 when the database is unreachable)
  - `integration/test_running_api.py`
- [x] `Dockerfile` and `docker-compose.yml` with `api` and `db`; `docker compose up -d --build --wait` works on a clean machine:
  - review 2 ran it from `git archive` with `--no-cache --pull`
  - CI job *Docker Compose and integration tests*
- [x] `.env.example` committed and `.env` ignored: `.gitignore`; `test_project_setup.py` checks that the example holds no real secrets
- [x] pytest with a `/health` test; ruff for lint and format: CI job *Lint and unit tests*
- [x] README: how to start and how to test. `test_project_setup.py` checks that the README commands match CI
- [x] GitHub Actions runs lint and tests on every pull request: `.github/workflows/ci.yml`, run 47123297269

## Decisions taken in this task
| Decision | Why | Where it is recorded |
|---|---|---|
| Python 3.12.16, FastAPI, SQLAlchemy 2 Core + psycopg 3, uv with `uv_build` | ADR-001; Core instead of ORM keeps the storage adapter thin | `pyproject.toml`, [[Layer - Storage]] (Code map) |
| `pgvector/pgvector:0.8.7-pg17` as the database (provisional) | ADR-003 is not decided yet; pgvector is the proposal | [[ADR-003 Storage and Vector Search]] |
| Every image pinned to an exact version | reproducible experiments | `test_every_base_image_is_pinned_to_an_exact_version` |
| Ports bound to `127.0.0.1` only | the laptop is on a company network | `test_compose_publishes_ports_on_localhost_only` |
| Runtime image runs as non-root `appuser` (uid 10001), with a HEALTHCHECK | basic security | `Dockerfile`, `test_project_setup.py` |
| The app refuses to start without a valid `DATABASE_URL` (fail fast in the lifespan); `SecretStr` for the URL | a broken configuration shows at start, not at the first request; the URL never appears in logs | `api/main.py`, `config.py`, `test_wiring.py` |
| `REQUIRE_INTEGRATION=1` in the compose `test` service: integration tests fail instead of skipping | a green run must mean the tests really ran | `tests/conftest.py`, `test_integration_guard.py` |
| Lint and unit tests run in a `python:3.12.16` container on the laptop | Defender Exploit Guard (an IT rule) blocks a local venv `python.exe`; never work around it | README, [[Deployment and Docker Setup#Lint and unit tests without a local Python]] |

## Log
| Date | Step | Result | Commit / PR |
|---|---|---|---|
| 2026-12-03 | red | all 25 unit tests failed (18 failed, 7 could not import) | `d7618aa` |
| 2026-12-03 | green | 25 unit and 4 integration tests pass; ruff clean | `ac72574` |
| 2026-12-03 | review 1 | APPROVE with 5 SHOULD FIX | — |
| 2026-12-03 | red, green | 7 new tests, then 32 unit and 4 integration tests pass | `aab16ae` · `fa401e1` |
| 2026-12-03 | review 2 | APPROVE with 2 SHOULD FIX | — |
| 2026-12-03 | red, green | `.dockerignore` must cover subfolders; `USER 0:0` caught | `576de54` · `5bcc676` |
| 2026-12-03 | review 3 | APPROVE, no findings | — |
| 2026-12-03 | merge | merged into `main` and pushed; CI 47123297269 green; Linear Done | `6010399` |
| 2026-12-03 | docs | NITs from review 3 fixed (survivor count, commit ids) | `a6290c0` |

## Tests and mutation evidence
Unit tests:
- `test_layout.py`
- `test_health_endpoint.py`
- `test_settings.py`
- `test_wiring.py`
- `test_integration_guard.py`
- `test_project_setup.py`

Integration tests:
- `test_database.py`
- `test_running_api.py`

Mutations: 9 of 9 killed. The table is in [[Implementation Plan#Mutation evidence for YAS-37]].

## Reviews
| Review | Verdict | Findings and how they were handled |
|---|---|---|
| 1 | APPROVE, 5 SHOULD FIX | Fixed in `fa401e1`:<br>- start fail-fast<br>- the `REQUIRE_INTEGRATION` guard<br>- stricter setup tests (5 mutations had survived)<br>- `--build` for the test image<br>- docs |
| 2 | APPROVE, 2 SHOULD FIX | Fixed in `5bcc676`:<br>- `.dockerignore` with `**/` patterns (17 unwanted paths reached the image)<br>- the non-root check catches `USER 0:0` |
| 3 | APPROVE | NITs fixed in `a6290c0` |

## Files and code map
- `vraag het sam/src/vraaghetsam/`:
  - `api/main.py`, `api/routes_health.py`, `api/dependencies.py` (composition root)
  - `config.py`
  - `ports/protocols.py`
  - `adapters/store/database.py`, `adapters/store/database_probe.py`
- `Dockerfile` (stages `base`, `test`, `runtime`), `docker-compose.yml`, `.env.example`, `.dockerignore`
- `docker/db/init/`
- `.github/workflows/ci.yml`

Code maps: [[Layer - Backend API#Code map ✅ (built in YAS-37)|Layer - Backend API, Code map]] · [[Layer - Storage#Code map ✅ (built in YAS-37)|Layer - Storage, Code map]]

## Lessons and gotchas
- **Defender blocks the venv:** run Python tooling in the container (see the README).
- **`git merge -F -`** cannot read from stdin on this machine: write the message to a file first.
- **A stage name in `FROM base`** is not an image: the pin test must skip stage names.
- **A mutation script must check a baseline and restore from a copy:** see [[Implementation Plan]], section "Tests for behaviour that already exists" (learned in [[YAS-70 CI package vulnerability audit and protected main]]).

## Open points and follow-ups
These are known gaps, not bugs. A later task picks them up:
- a `caplog` test that the probe never logs the full driver message (it may contain the URL)
- an import-boundary test: no `sqlalchemy` or `fastapi` in `domain/`
- a test that `connect_timeout` stays set
- a slimmer runtime image
- GitHub Actions pinned by commit SHA instead of a tag
- the httpx warning in the test output
- ~~CI step with `if: false` or `|| true`~~: caught since YAS-70
