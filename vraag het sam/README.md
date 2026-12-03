# Vraag het Sam: backend

Backend MVP of *Vraag het Sam*: it answers HR questions with Claude, based on selected HR documents, and cites its sources (RAG). Built with Python 3.12, FastAPI, PostgreSQL + pgvector and Docker.

Background, architecture and decisions are in the knowledge vault: [`../vraag het sam obsidian vault/00 Start/Home.md`](../vraag%20het%20sam%20obsidian%20vault/00%20Start/Home.md). The way of working (TDD, review, task order) is in the [Implementation Plan](../vraag%20het%20sam%20obsidian%20vault/01%20Project/Implementation%20Plan.md).

## Requirements
- [Docker](https://docs.docker.com/get-docker/) with Docker Compose v2
- [uv](https://docs.astral.sh/uv/), only to run lint and unit tests outside Docker (`uv` installs Python 3.12 itself)

## Start
Run everything from this folder (`vraag het sam/`).

```bash
cp .env.example .env                 # then set your own POSTGRES_PASSWORD in .env
docker compose up -d --build --wait  # starts the api and db containers, waits until both are healthy
```

About `POSTGRES_PASSWORD`:
- Use only letters, digits, `-` and `_`. Compose puts it unchanged into the database URL, so characters such as `@` or `%` break the connection (`/health` then answers 503), and Compose treats `$` as the start of a variable.
- The database takes the password only on its **first** start. To change it later, run `docker compose down -v` (this deletes all data) and start again.

Check it: open http://localhost:8000/health. You should see `{"status":"ok","database":"ok"}`. The API docs are at http://localhost:8000/docs.

| Goal | Command |
|---|---|
| Follow the API logs | `docker compose logs -f api` |
| Stop (data is kept) | `docker compose down` |
| Reset the database (deletes all data) | `docker compose down -v` |

## Tests
```bash
uv sync                                       # install the locked dependencies into .venv
uv run ruff check . && uv run ruff format --check .   # lint
uv run pytest                                 # unit tests (integration tests are skipped)
docker compose --profile test run --rm --build test   # integration tests against the real database and API
```

`--build` rebuilds the test image, so it always runs the current tests. The test service sets `REQUIRE_INTEGRATION=1`: if the integration tests cannot reach a database, the run fails instead of skipping them.

**No local Python?** On a managed Windows laptop, Defender may block the new `python.exe` of a virtual environment (an IT rule: do not work around it). Run lint and unit tests in a container instead, from the repository root (PowerShell):

```powershell
docker run --rm -v "${PWD}:/repo" -w "/repo/vraag het sam" `
  -e UV_PROJECT_ENVIRONMENT=/tmp/venv -e UV_LINK_MODE=copy -e GIT_CONFIG_COUNT=1 `
  -e GIT_CONFIG_KEY_0=safe.directory -e GIT_CONFIG_VALUE_0='*' python:3.12.16 `
  sh -c "pip install -q uv==0.13.12 && uv sync --locked -q && uv run ruff check --no-cache . && uv run ruff format --no-cache --check . && uv run pytest -m 'not integration' -p no:cacheprovider"
```

Unit tests replace the database with fakes and need nothing running. Integration tests need the stack: start it first with `docker compose up -d --build --wait`.

## Dependency audit
Every package version is fixed in `uv.lock`. The audit checks all of them, runtime and dev tools, against two databases of known vulnerabilities: PyPI (which also checks that the hashes in `uv.lock` are PyPI's real ones) and [OSV](https://osv.dev) (which adds the GitHub advisories):

```bash
uv lock --check   # uv.lock still matches pyproject.toml
uv export --locked --all-groups --no-emit-project --format requirements-txt -o /tmp/requirements.txt
uv run pip-audit --strict --disable-pip --require-hashes --vulnerability-service pypi -r /tmp/requirements.txt
uv run pip-audit --strict --disable-pip --require-hashes --vulnerability-service osv -r /tmp/requirements.txt
```

If it finds a vulnerability, upgrade the package (`uv lock --upgrade-package <name>`), run the tests, and open a pull request. On a laptop without a local Python, run the same commands inside the `python:3.12.16` container shown above.

## CI and the protected `main` branch
CI (`.github/workflows/ci.yml` in the repository root) has three jobs:
- **Lint and unit tests**, including the `uv.lock` check
- **Dependency audit**
- **Docker Compose and integration tests**

They run on every pull request, on every push to `main`, every Monday morning (the weekly audit for new vulnerabilities) and on demand (Actions → CI → *Run workflow*).

`main` is protected. Changes arrive only through a pull request, and only when all three jobs are green on an up-to-date branch. This also applies to admins.

## Layout
```
src/vraaghetsam/
  api/            L8 Backend API: FastAPI app, routes, composition root (dependencies.py)
  ingestion/      L1-L2 PDF intake, chunking, indexing            (from YAS-55)
  retrieval/      L5 search over active document versions         (from YAS-57)
  generation/     L6-L7 Claude answers and citation checks        (from YAS-58)
  domain/         entities, no framework code
  ports/          interfaces (typing.Protocol)
  adapters/       database, embedding model and Claude adapters
  observability/  answer log, latency, cost                       (from YAS-62)
  config.py       settings from environment variables
tests/
  unit/           fast, no network, ports replaced by fakes
  integration/    real containers (marker: integration)
docker/db/init/   SQL that runs on the first start of the database (creates pgvector)
```

## Rules
- Never commit `.env`, API keys or HR documents. `.env.example` lists the settings.
- New behaviour starts with a failing test (TDD). See the Implementation Plan.
