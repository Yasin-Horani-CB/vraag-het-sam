---
type: project
tags: [project, process, plan, tdd]
status: active
related: ["[[Way of Working]]", "[[Phasing and Timeline]]", "[[Goals and Acceptance Criteria]]", "[[Deployment and Docker Setup]]"]
updated: 2026-12-03
---
# Implementation Plan

Up: [[Project Overview]] · Process: [[Way of Working]] · Backlog: Linear project *Vraag het Sam – HR RAG backend MVP* (team YAS)

Claude and Yasin follow this plan to build the backend **one Linear task at a time**, using **test-driven development (TDD)**. It covers what happens in each task, when a task is done, and the order of the tasks.

## Ground rules ✅ (decided 2026-12-03)
1. **One task at a time.** Claude does not start the next task until the current one is finished, reviewed and pushed, and Yasin says **"next" / "volgende"**.
2. **Test first (TDD).** Every behaviour starts as a test that **fails** (red). A failing test is the right start: it shows the behaviour does not exist yet. A new test that **passes before the code exists is a wrong test** because it tests nothing new. Sharpen it until it fails for the right reason, then write the code.
3. **Independent review.** When all tests pass, a **fresh agent** reviews the change. It did not write the code. It checks the task's acceptance criteria and runs the tests again itself.
4. **Push only after approval.** Claude merges into `main` and pushes to GitHub only after the independent review approves.
5. **The vault stays current.** Each task updates the vault (code map, commands, decisions) before the review.

## The loop for each task
```mermaid
flowchart TD
  S["Yasin: 'next'"] --> P["1. Start the task<br/>Linear → In Progress<br/>one branch per task"]
  P --> R["2. RED: write tests from the acceptance criteria"]
  R --> RF{"Do the new tests fail?"}
  RF -- "no, a test passes" --> FIX["The test is wrong: sharpen it"] --> R
  RF -- "yes, for the right reason" --> RC["Commit: test(YAS-nn) … (red)"]
  RC --> G["3. GREEN: write the least code that makes the tests pass"]
  G --> GT{"All tests and lint pass?"}
  GT -- no --> G
  GT -- yes --> RE["4. REFACTOR: clean up; tests stay green"]
  RE --> V["5. Update the vault"]
  V --> GC["Commit: feat(YAS-nn) … (green)"]
  GC --> IR["6. Push the branch, open a pull request<br/>Linear → In Review<br/>a fresh agent reviews; CI runs on the PR"]
  IR --> OK{"Approved and CI green?"}
  OK -- "changes requested or CI red" --> CH["Linear → In Progress<br/>comment with the findings"] --> G
  OK -- yes --> M["7. Merge the pull request<br/>Linear → Done"]
  M --> RP["8. Report to Yasin and wait"]
  RP --> S
```

### 1. Start the task
- The next task is the first open row in [[#Code tasks (Claude, one at a time)]] whose dependencies are Done.
- Check the [[#Definition of Ready]].
- In Linear, set the status to **In Progress**.
- In Git, run `git switch -c <Linear branch name>` from an up-to-date `main` (for example `yhorani/yas-37-project-setup-fastapi-skeleton-with-docker`).

### 2. Red
- Turn each acceptance criterion into at least one test. Start with unit tests. Write an integration test when the behaviour crosses a container boundary (database, embedding service, Claude).
- Run the tests. **Each new test must fail because the behaviour is missing** (an `ImportError`, a 404, a wrong value). A failure from a typo or a broken setup does not count.
- If a test passes now, it is wrong or a duplicate. Fix it before you write any code.
- Commit the failing tests as `test(YAS-nn): <what> (red)`. This commit is the TDD evidence for the dossier.

### 3. Green
- Write the least code that makes the tests pass. Add no feature without a test.
- Run all the tests, not only the new ones, and run the linter.

### 4. Refactor
- Remove duplication, improve names and respect the module boundaries ([[TPL Code Scaffold - Module Layout]]). The tests stay green after every change.

### 5. Update the vault
- Fill in the **Code map** of each layer note that the task touched.
- Update any commands, settings and diagrams that changed ([[Deployment and Docker Setup]], [[Project Diagrams]]).
- Record every new decision. A small one goes in the layer note; a large one becomes an ADR ([[TPL ADR]]).
- Update the status in [[#Task order]] and add a row to the [[#Progress log]].
- Commit as `feat(YAS-nn): <what> (green)` (or `fix`, `chore`, `docs`).

### 6. Pull request and independent review (In Review)
- Push the branch and open a **pull request** to `main`. CI runs all its jobs on it ([[#CI pipeline and the protected main branch]]).
- In Linear, set the status to **In Review** and add the PR link.
- Claude starts a **fresh agent** and gives it only three things: the task's acceptance criteria, the branch, and the commands to run. It does **not** get Claude's own conclusions.
- The reviewer:
  1. runs lint, the unit tests and the integration tests itself
  2. checks every acceptance criterion
  3. checks that the red commit comes before the green commit
  4. goes through the [[#Review checklist]]
  5. answers **APPROVE** or **CHANGES REQUESTED**, with findings
- If it requests changes, set the task back to **In Progress** in Linear with a comment that lists the findings, and return to step 3. After the fix, a new fresh agent reviews again.

### 7. Merge the pull request
- Merge only when **both** are true: the review says APPROVE, and all CI checks on the PR are green.
- Merge the PR on GitHub with a merge commit. `main` is protected, so GitHub refuses the merge while a check is red or the branch is behind `main` (since YAS-70).
- Update the local `main` (`git pull`).
- In Linear, set the status to **Done** with a comment: what was built, the test results, the review verdict, the PR link and the commit ids.
- Changes made only to documentation also go through a pull request.

### 8. Report and wait
- Claude reports to Yasin:
  - what was done
  - the test results
  - the review verdict
  - what Yasin must do, if anything
  - which task is next
- Then Claude **waits** for "next".

## Definition of Ready
- The task has acceptance criteria in Linear.
- Its dependencies in [[#Task order]] are Done.
- The inputs it needs exist, for example an API key or sample PDFs. If they don't, Claude asks Yasin before starting.
- Any open decision the task needs is either taken, or recorded as a provisional choice (🟡) that the task mentions.

## Definition of Done
- [ ] Every acceptance criterion is met and covered by at least one test
- [ ] The red commit comes before the green commit in the history
- [ ] `ruff check`, `ruff format --check`, the unit tests and the integration tests all pass
- [ ] No secrets, `.env` files or HR documents in git or in the image
- [ ] Vault updated: code map, commands, decisions, task status
- [ ] Independent review: **APPROVE**
- [ ] Merged into `main` and pushed; CI is green
- [ ] Linear is set to **Done**, with a closing comment

## Review checklist
On top of the acceptance criteria, the reviewer checks the hard rules (CLAUDE.md) and the code quality:
- **Grounded or nothing:** citations only come from `active` versions (from YAS-58/59 on)
- **Ports and adapters:** no SDK, HTTP or database calls outside `adapters/`
- **Prompt injection:** document and question text is treated as data
- **Errors:** clean error responses, no stack traces sent to the client, no ungrounded fallback answer
- **Data protection:** no secrets, real HR documents or personal data in code, tests, logs or fixtures
- **Tests:** they test behaviour, not implementation details; unit tests make no network calls and use fakes for the ports
- **Housekeeping:** versions are pinned; the README and the vault are updated

## Test levels and commands
Run the commands from the code folder `vraag het sam/`.

| Level | What it covers | Where it runs | Command |
|---|---|---|---|
| Lint | ruff check and format | local, CI | `uv run ruff check .` · `uv run ruff format --check .` |
| Unit | one module at a time; ports replaced by fakes; no network, no database | local, CI | `uv run pytest -m "not integration"` |
| Integration | real PostgreSQL + pgvector in real containers | Docker Compose, CI | `docker compose --profile test run --rm --build test` |
| Smoke | the stack starts and `/health` answers | Docker Compose, CI | `docker compose up -d --build --wait`, then open http://localhost:8000/health |
| Lock file | `uv.lock` still matches `pyproject.toml` | local, CI | `uv lock --check` |
| Dependency audit | every locked package (runtime and dev) against two databases of known vulnerabilities: PyPI (also checks that the locked hashes are PyPI's) and OSV (adds the GitHub advisories) | local, CI, weekly | `uv export --locked --all-groups --no-emit-project --format requirements-txt -o /tmp/requirements.txt`, then `uv run pip-audit --strict --disable-pip --require-hashes --vulnerability-service pypi -r /tmp/requirements.txt` and the same with `--vulnerability-service osv` |
| Evaluation | the 50 questions, kept apart from development ([[Evaluation Strategy]]) | later (Phase 5) | — |

- `--build` rebuilds the test image, so the integration tests are always the current ones.
- The `test` service sets `REQUIRE_INTEGRATION=1`. Without a database, the run **fails** instead of skipping, so a green run always means that the integration tests really ran.
- ⚠️ **On the Consumentenbond laptop** a local Python environment does not run. Microsoft Defender Exploit Guard, an IT rule, blocks the new `python.exe` in a venv. We do not work around the rule. Run lint and unit tests in a Linux container instead ([[Deployment and Docker Setup#Lint and unit tests without a local Python]]). CI uses the normal `uv` commands from the table.

Never use the evaluation set to make a test pass ([[Way of Working#Research discipline ✅]]).

### Tests for behaviour that already exists: prove them with a mutation
Sometimes a review finds that existing, correct behaviour has no real test. A new test for it passes at once, so it cannot be red first. In that case, prove the test instead:
1. Break the code on purpose, in a throwaway copy (a **mutation**). For example, remove `USER appuser` or publish a port on all interfaces.
2. Check that the test now **fails**.
3. Record the mutations and their results in the commit message or the progress log.

A test that survives a mutation is too weak. Sharpen it.

A mutation script can lie, too (lesson from YAS-70). It must:
- **check a baseline:** all tests pass on the unmutated copy before any mutation runs
- **check that each mutation was applied:** the file really changed (watch out for CRLF line endings from the Windows checkout)
- **restore from a saved copy:** `git checkout` brings back the last *commit*, not uncommitted work

Otherwise a "killed" can come from the wrong file, and a "survived" from a mutation that never happened.

## CI pipeline and the protected main branch
`.github/workflows/ci.yml` (since YAS-37 and YAS-70) has three jobs, which run on every pull request, every push to `main`, every Monday at 06:17 UTC and on demand:

| Job (status check) | What it guards |
|---|---|
| **Lint and unit tests** | `uv lock --check`, ruff check and format, unit tests |
| **Dependency audit** | `pip-audit` on every locked package, against PyPI and against OSV; a known vulnerability fails it. The weekly run finds new vulnerabilities without a code change |
| **Docker Compose and integration tests** | builds the images, starts the stack, smoke-tests `/health`, runs the integration tests (these fail instead of skipping) |

`main` is **protected** (since YAS-70):
- changes arrive only through a pull request
- all three checks must be green, on a branch that is up to date with `main`
- no force push and no deletion
- this also applies to admins

When the audit finds a vulnerability: run `uv lock --upgrade-package <name>`, run the tests, and open a PR. If no fix exists yet, record the risk in the [[Risk Register]] and decide with Yasin.

## Git and naming
- **Branch:** the Linear branch name (`yhorani/yas-nn-…`). Linear links the branch to the issue.
- **Commits:** Conventional Commits with the issue key, for example `test(YAS-37): health endpoint (red)` and `feat(YAS-37): FastAPI skeleton with Docker Compose (green)`.
- **`main`** holds only reviewed code with passing tests. It is protected: changes go through a pull request with green checks ([[#CI pipeline and the protected main branch]]).
- **Pull request:** one per task, titled `YAS-nn: <task title>`. The description lists the acceptance criteria, the test results and the review verdict.

## Task order
Claude builds the **code tasks** in this order. Yasin owns the **non-code tasks**. Some of those produce inputs that a code task needs (column *Needs*). If an order or dependency here differs from the relations in Linear, Linear wins; update this table.

### Code tasks (Claude, one at a time)
| # | Linear | Task | Needs | Status |
|---|---|---|---|---|
| 1 | YAS-37 | Project setup: FastAPI skeleton, Docker Compose, pgvector, pytest, ruff, CI | uv + Python 3.12, Docker | ✅ Done (2026-12-03) |
| 1b | YAS-70 | CI: package vulnerability audit and protected `main` (asked for by Yasin on 2026-12-03) | #1 ✅ | 🔍 In Review |
| 2 | YAS-38 | Embedding service in Docker (bge-m3) and the EmbeddingModel adapter | #1 ✅; provisional model **bge-m3** chosen on 2026-12-03 ([[ADR-004 Embedding Model]]) | ⏭️ Next |
| 3 | YAS-39 | End-to-end RAG prototype on sample PDFs | #2; Claude API key and 2–3 sample PDFs (YAS-36) | ⏳ |
| 4 | YAS-55 | PDF intake (docling) and admin add/replace/delete | #3; ADR-002 to ADR-004 decided (YAS-54) | ⏳ |
| 5 | YAS-56 | Chunking, embedding and storage, with version switching | #4 | ⏳ |
| 6 | YAS-57 | Retrieval with status filter and threshold | #5 | ⏳ |
| 7 | YAS-58 | Claude answers from the sources only, plus the "insufficient information" reply | #6; API key | ⏳ |
| 8 | YAS-59 | Citation checks | #7 | ⏳ |
| 9 | YAS-60 | API: login, input checks, error handling | #8 | ⏳ |
| 10 | YAS-62 | Logging, latency and cost per answer | #8 | ⏳ |
| 11 | YAS-61 | Minimal test interface | #9 | ⏳ |
| 12 | YAS-63 | At least 10 reliability and security tests, prompt injection included | #9, #10 | ⏳ |

Tasks #1–#3 are Phase 0 prototype work, before the official start on 8 Feb 2027. Tasks #4 and later start once the ADRs are fixed (9 Apr 2027), unless Yasin decides otherwise ([[Phasing and Timeline]]). Adapters needed only for an experiment (for example Chroma for E3 or Voyage for E4) are built inside that experiment's task, using the same loop.

### Non-code tasks (Yasin; Claude helps when asked)
| Linear | Task | Phase | Feeds |
|---|---|---|---|
| YAS-35 | Turn on sprints (cycles) in Linear | 0 | planning |
| YAS-36 | Dev environment and access: Claude API key, sample PDFs, Docker Desktop licence (uv and Python 3.12 were installed by Claude on 2026-12-03) | 0 | #1–#3 |
| YAS-40 – YAS-45 | Start and analysis: HR PDFs, interviews, baseline, MoSCoW, research plan, capacity | 1 | #4 and later |
| YAS-46 | Development question set | 2 | #6–#8 |
| YAS-47 – YAS-51 | Experiments E1–E6 | 2 | YAS-54 |
| YAS-52 – YAS-54 | Provisional design, technical design, decide ADR-002 to ADR-004 | 2 | #4 and later |
| YAS-64 – YAS-69 | School milestone, pilot, growth tests, final evaluation, dossier, handover | 3–6 | — |

## Progress log
| Date | Task | Result | Commits |
|---|---|---|---|
| 2026-12-03 | YAS-36 (part) | uv 0.13.12 and Python 3.12.16 installed with uv | — |
| 2026-12-03 | YAS-37 | **Red:** all 25 unit tests failed before the code existed. 18 failed and 7 could not be imported. The commit message says "22", which is a counting error. **Green:** 25 unit tests and 4 integration tests pass and `ruff` is clean. The stack starts with `docker compose up -d --build --wait`; `/health` is `ok`, or `503` with the database stopped. A Defender rule blocks a local venv, so lint and tests ran in a container. | `d7618aa` (red) · `ac72574` (green) |
| 2026-12-03 | YAS-37, review 1 | **APPROVE** with 5 SHOULD FIX points, all fixed in this task. **Red:** 7 new tests failed. **Green:** 32 unit tests and 4 integration tests pass. The app refuses to start without a valid `DATABASE_URL`; the engine is released at shutdown. Required integration tests fail instead of skipping (`REQUIRE_INTEGRATION=1`). The test image is rebuilt (`--build`). Stricter setup tests caught 7 of 7 mutations (review 1 found 5 that survived); see [[#Mutation evidence for YAS-37]]. | `aab16ae` (red) · `fa401e1` (green) |
| 2026-12-03 | YAS-37, review 2 | **APPROVE**, with 2 SHOULD FIX points that are now fixed. Review 2 also confirmed that the 5 points from review 1 are fixed, using a clean-machine run (`git archive`, `--no-cache`, `--pull`). **Red:** 1 new test failed (`.dockerignore` must cover subfolders). **Green:** `.dockerignore` uses `**/` patterns, so the host `__pycache__` is no longer in the image. The non-root check also catches `USER 0:0`. Old command hints, the password wording and the Testcontainers line are corrected. | `576de54` (red) · `5bcc676` (green) |
| 2026-12-03 | YAS-37, review 3 (focused on the review-2 fixes) | **APPROVE**, with no blockers and no SHOULD FIX points. The reviewer re-ran all 9 mutations (all killed) and a throwaway test build: 17 unwanted paths reached the image before the fix and 0 after. **Merged** into `main` and pushed. The GitHub Actions run 47123297269 is **green** for both jobs. Linear YAS-37 is **Done**. | `6010399` (merge) |
| 2026-12-03 | YAS-70 | **Red:** 5 new tests failed (lock check, audit job, weekly and on-demand triggers, `pip-audit` as a dev dependency, README). 1 regression guard passed from the start (no step may pass silently); it is proven by mutation instead. **Green:** 39 unit tests pass, `ruff` is clean, `uv lock --check` is OK and `pip-audit` finds no known vulnerabilities in the locked packages. 8 of 8 CI mutations killed; see [[#Mutation evidence for YAS-70]]. | `1d4ff68` (red) · `af4a261` (green) |
| 2026-12-03 | YAS-70, self-check against the acceptance criteria | The criteria name **PyPI and OSV**; the audit asked only OSV. **Red:** 1 new test failed (`test_dependency_audit_asks_both_pypi_and_osv`). **Green:** the audit job runs `pip-audit` against PyPI (which also checks that the locked hashes are PyPI's) and against OSV. 40 unit tests pass and both audits find no known vulnerabilities. 11 of 11 CI mutations killed. PR [#1](https://github.com/Yasin-Horani-CB/vraag-het-sam/pull/1) is open. | `ceef010` (red) · green: see the PR |

### Mutation evidence for YAS-70
Applied to `ci.yml` in a throwaway copy, inside a container, with a passing baseline first and a check that each mutation really changed the file (`mutate-ci.sh`, in the task's Linear comments).

| # | Mutation (deliberate fault) | Caught by | Result |
|---|---|---|---|
| 1 | Unit-test step ends with `\|\| true` | `test_no_ci_step_can_pass_silently` | killed |
| 2 | Audit step `continue-on-error: true` | same test | killed |
| 3 | Audit job `continue-on-error: true` | same test | killed |
| 4 | Unit-test step `if: false` | same test | killed |
| 5 | `pip-audit` without `--strict` | `test_dependency_audit_job_checks_every_locked_package` | killed |
| 6 | Export without `--all-groups` (dev tools not audited) | same test | killed |
| 7 | `uv lock --check` replaced by `echo skipped` | `test_ci_checks_that_the_lock_file_matches_pyproject` | killed |
| 8 | Weekly `schedule` removed | `test_dependency_audit_also_runs_weekly_and_on_demand` | killed |
| 9 | PyPI audit step removed | `test_dependency_audit_asks_both_pypi_and_osv` | killed |
| 10 | Both audits ask OSV | same test | killed |
| 11 | Second audit (OSV) without `--strict` | `test_dependency_audit_checks_every_locked_package` | killed |

This closes the first known gap of YAS-37 below (a CI step with `if: false`, or `pytest … || true`).

### Mutation evidence for YAS-37
Each mutation was applied to a throwaway copy of the repo, inside a container. The named test had to **fail**. The script is in the task's Linear comments; repeat it with `sh mutate.sh`.

| # | Mutation (deliberate fault) | Caught by | Result |
|---|---|---|---|
| 1 | Runtime stage without `USER appuser` | `test_runtime_is_the_default_stage_and_runs_as_non_root_with_a_healthcheck` | killed |
| 2 | Runtime stage `USER 0:0` | same test | killed |
| 3 | API port `"8000:8000"` (all interfaces) | `test_compose_publishes_ports_on_localhost_only` | killed |
| 4 | `python:3.12-slim` (floating tag) | `test_every_base_image_is_pinned_to_an_exact_version` | killed |
| 5 | `uv:0` (floating tag) | same test | killed |
| 6 | `pgvector:pg17` (floating tag) | `test_compose_has_an_api_and_an_exactly_pinned_pgvector_database` | killed |
| 7 | Composition root returns an always-healthy probe | `test_wiring.py::test_health_uses_the_real_database_probe` | killed |
| 8 | CI unit-test step commented out | `test_ci_runs_lint_and_all_tests_on_every_pull_request` | killed |
| 9 | `.dockerignore` excludes `__pycache__` only at the root | `test_dockerignore_also_excludes_secrets_and_caches_in_subfolders` | killed |

Review 2 independently ran 11 variants of mutations 1–8 (all killed) and 25 of its own: 18 killed, 7 survived. One survivor, runtime `USER 0:0`, is now caught (mutation 2). The other 6 are known gaps for later tasks:
- ~~CI step with `if: false`, or `pytest … || true`~~ (caught since YAS-70)
- the probe logging the full driver message (needs a `caplog` test)
- `connect_timeout` removed
- `sqlalchemy` imported in `domain/` (needs an import-boundary test)
- runtime stage `FROM test`, which `docker build` itself catches
