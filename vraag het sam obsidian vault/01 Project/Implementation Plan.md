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
  GC --> IR["6. Linear → In Review<br/>a fresh agent reviews and runs the tests again"]
  IR --> OK{"Approved?"}
  OK -- "changes requested" --> CH["Linear → In Progress<br/>comment with the findings"] --> G
  OK -- yes --> M["7. Merge into main and push<br/>Linear → Done"]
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

### 6. Independent review (In Review)
- In Linear, set the status to **In Review**.
- Claude starts a **fresh agent** and gives it only three things: the task's acceptance criteria, the branch, and the commands to run. It does **not** get Claude's own conclusions.
- The reviewer:
  1. runs lint, the unit tests and the integration tests itself
  2. checks every acceptance criterion
  3. checks that the red commit comes before the green commit
  4. goes through the [[#Review checklist]]
  5. answers **APPROVE** or **CHANGES REQUESTED**, with findings
- If it requests changes, set the task back to **In Progress** in Linear with a comment that lists the findings, and return to step 3. After the fix, a new fresh agent reviews again.

### 7. Merge and push
- Merge the branch into `main` with `git merge --no-ff`. Run the tests once more on `main`. Push `main` and the branch.
- In Linear, set the status to **Done** with a comment: what was built, the test results, the review verdict and the commit ids.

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

## Git and naming
- **Branch:** the Linear branch name (`yhorani/yas-nn-…`). Linear links the branch to the issue.
- **Commits:** Conventional Commits with the issue key, for example `test(YAS-37): health endpoint (red)` and `feat(YAS-37): FastAPI skeleton with Docker Compose (green)`.
- **`main`** holds only reviewed code with passing tests.

## Task order
Claude builds the **code tasks** in this order. Yasin owns the **non-code tasks**. Some of those produce inputs that a code task needs (column *Needs*). If an order or dependency here differs from the relations in Linear, Linear wins; update this table.

### Code tasks (Claude, one at a time)
| # | Linear | Task | Needs | Status |
|---|---|---|---|---|
| 1 | YAS-37 | Project setup: FastAPI skeleton, Docker Compose, pgvector, pytest, ruff, CI | uv + Python 3.12, Docker | ✅ Done (2026-12-03) |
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
- CI step with `if: false`, or `pytest … || true`
- the probe logging the full driver message (needs a `caplog` test)
- `connect_timeout` removed
- `sqlalchemy` imported in `domain/` (needs an import-boundary test)
- runtime stage `FROM test`, which `docker build` itself catches
