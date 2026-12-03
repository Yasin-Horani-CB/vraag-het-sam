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
1. **One task at a time, no idle waiting.** At most one task is In Progress and one is In Review (WIP limit). While CI or the review of task N runs, Claude starts task N+1 locally: the branch, the task note and the red tests. Claude pushes N+1 only after N is merged. If N goes back to In Progress for its fix round, N+1 pauses: set it back to Todo in Linear (its local branch stays) and finish N first ([[Way of Working#Pace and status]]).
2. **Test first (TDD), matched to the kind of task.** Every behaviour starts as a test that **fails** (red). A failing test is the right start: it shows the behaviour does not exist yet. A new test that **passes before the code exists is a wrong test** because it tests nothing new. Sharpen it until it fails for the right reason, then write the code. How much testing each kind of task needs: [[#TDD by kind of task]].
3. **Independent review.** When all tests pass, a **fresh agent** reviews the change. It did not write the code. It judges the change against the task's acceptance criteria in Linear, runs everything again itself, and sorts each finding itself (step 6).
4. **Merge only when nothing blocks.** Claude pushes the task branch and opens a pull request. Claude merges that pull request into `main` only when no MUST FIX or SHOULD FIX is open and CI is green. `main` itself is protected: nobody pushes to it directly.
5. **The vault stays current.** Each task updates the vault (code map, commands, decisions) before the review.

## The loop for each task
```mermaid
flowchart TD
  S["Next task<br/>(starts locally while the previous one is in review)"] --> P["1. Start the task<br/>Linear → In Progress<br/>one branch per task"]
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
  IR --> OK{"No MUST/SHOULD FIX open<br/>and CI green?"}
  OK -- "MUST/SHOULD FIX or CI red" --> CH["Linear → In Progress<br/>one fix round, at most one re-review"] --> G
  OK -- yes --> M["7. Merge the pull request<br/>Linear → Done"]
  M --> RP["8. Report to Yasin"]
  RP --> S
```

### 1. Start the task
- The next task is the first open row in [[#Code tasks (Claude, one at a time)]] whose dependencies are Done.
- Check the [[#Definition of Ready]].
- In Linear, set the status to **In Progress**.
- In Git, run `git switch -c <Linear branch name>` from an up-to-date `main` (for example `yhorani/yas-37-project-setup-fastapi-skeleton-with-docker`).
- Create the **task note** `09 Tasks/YAS-nn <task title>.md` from [[TPL Task Note]], and make it the active task in [[Tasks Index]]. From now on, update its **Resume here** block after every step of the loop, so a new session can continue mid-task.
- **Keep it small.** If the change will likely exceed about 300 lines of diff (the lock file not counted), split the task in Linear first.

### 2. Red
- How much to test depends on the kind of task ([[#TDD by kind of task]]). For core logic, turn each acceptance criterion into at least one test and start with unit tests. Write an integration test when the behaviour crosses a container boundary (database, embedding service, Claude).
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
- Update the task note: the log, the evidence for each acceptance criterion, the decisions and **Resume here**.
- Commit as `feat(YAS-nn): <what> (green)` (or `fix`, `chore`, `docs`).

### 6. Pull request and independent review (In Review)
Review rules decided by Yasin on 2026-12-03.
- First run the [[#Before review]] checklist yourself. A reviewer's time goes to what Claude could not find, not to what Claude could have checked.
- Push the branch and open a **pull request** to `main`. CI runs all its jobs on it ([[#CI pipeline and the protected main branch]]).
- In Linear, set the status to **In Review** and add the PR link.
- Claude starts a **fresh agent** and always gives it the same short **review kit**:
  1. the acceptance criteria from Linear, word for word
  2. the PR link
  3. one command that runs everything: `scripts/check.sh` (from YAS-71 on; until then, the commands in the README)
  4. what is out of scope
  5. these review rules

  The reviewer does **not** get Claude's own conclusions.
- The reviewer:
  1. runs everything itself
  2. checks every acceptance criterion
  3. checks that the red commit comes before the green commit, where the task needs TDD ([[#TDD by kind of task]])
  4. goes through the [[#Review checklist]]
  5. answers **APPROVE** or **CHANGES REQUESTED**
- **The reviewer sorts each finding itself.** Claude does not change that sorting.
  - **MUST FIX** or **SHOULD FIX**: only a real bug or a missed acceptance criterion. A broken hard rule from `CLAUDE.md` counts as a real bug.
  - **Follow-up**: everything else, such as wording, style, extra hardening or an idea. Follow-ups go in the task note and do not block the merge.
- **If the review requests changes:** set the task back to **In Progress** in Linear, with a comment that lists the findings. Then do **one fix round**: fix all MUST FIX and SHOULD FIX points together, in one red commit and then one green commit. Run the [[#Before review]] checklist again, for the fixes.
- **At most one re-review per task.** A fresh agent, with the same kit, checks only the fixes.
- **After the re-review:** each point that is left becomes a new Linear task. If a real bug is left, **stop**. Tell Yasin in three sentences what is going on, and ask what to do.

### 7. Merge the pull request
- Merge only when **both** are true:
  - no MUST FIX or SHOULD FIX is open: the review approves, or after the one re-review only follow-ups and new tasks are left
  - all CI checks on the PR are green
- Merge the PR on GitHub with a merge commit. `main` is protected, so GitHub refuses the merge while a check is red or the branch is behind `main` (since YAS-70).
- **Auto-merge** (decided by Yasin on 2026-12-03): once no MUST FIX or SHOULD FIX is open, Claude turns on auto-merge for the PR. GitHub then merges it as soon as every required check is green, so nobody has to wait for CI. Auto-merge never replaces the review.
- Update the local `main` (`git pull`).
- In Linear, set the status to **Done** with a comment: what was built, the test results, the review verdict, the PR link and the commit ids.
- Changes made only to documentation also go through a pull request.

### 8. Report and continue
- Along the way, Claude sends Yasin one short line in Dutch at each milestone: pushed, CI green or red, the review verdict, merged ([[Way of Working#Pace and status]]).
- At the end of the task, Claude reports:
  - what was done
  - the test results
  - the review verdict
  - what Yasin must do, if anything
  - which task is next
- Then Claude goes on with the next task. Yasin said on 2026-12-03: "als je klaar bent begin met de volgende taak".

## Definition of Ready
- The task has acceptance criteria in Linear.
- Its dependencies in [[#Task order]] are Done.
- The inputs it needs exist, for example an API key or sample PDFs. If they don't, Claude asks Yasin before starting.
- Any open decision the task needs is either taken, or recorded as a provisional choice (🟡) that the task mentions.

## Definition of Done
- [ ] Every acceptance criterion is met, with the evidence its kind of task needs ([[#TDD by kind of task]]): a test, or for an experiment the experiment log
- [ ] Where the task needs TDD, the red commit comes before the green commit in the history
- [ ] `ruff check`, `ruff format --check`, the unit tests and the integration tests all pass
- [ ] No secrets, `.env` files or HR documents in git or in the image
- [ ] Vault updated: code map, commands, decisions, task status
- [ ] Task note complete: evidence for each criterion, the reviews and the follow-ups; **Resume here** says done; [[Tasks Index]] updated
- [ ] Independent review: no MUST FIX or SHOULD FIX open; follow-ups are in the task note or in a new Linear task
- [ ] The pull request is merged into `main`; CI is green on the PR and on `main`
- [ ] Linear is set to **Done**, with a closing comment

## Before review
Claude runs this checklist **before** the review, and again before the re-review. Record the result in the PR description.
- [ ] **Acceptance criteria, word for word:** tick each Linear criterion with its evidence (a test name, command output or CI run id). A criterion that names two things, such as "PyPI and OSV", needs evidence for both.
- [ ] **Every claim is proven:** each sentence in the docs, step names and comments that says what the system does is backed by a command or a test. If it is not, remove the claim. Example: "pip-audit checks the hashes" was false; `uv sync --locked` does it, and a tampered `uv.lock` proves it.
- [ ] **No stale lines:** grep the README, both `CLAUDE.md` files and the vault for the words this change touches. Fix every line that is now wrong.
- [ ] **Proof in proportion to the risk:** use mutations only for the core of the task, the behaviour its acceptance criteria ask for. We guard against mistakes, not against someone who deliberately changes our own CI or tests. How much to test depends on the kind of task ([[#TDD by kind of task]]).
- [ ] **Small PR:** under about 300 lines of diff, the lock file not counted. If it is bigger, split the task in Linear.
- [ ] **Review kit ready:** the acceptance criteria, the PR link, the one command and what is out of scope (step 6).

## Review checklist
The reviewer judges the change against the acceptance criteria in Linear. On top of them, it checks the hard rules (CLAUDE.md) and the code quality. Only a real bug or a missed criterion is MUST FIX or SHOULD FIX; everything else is a follow-up (step 6).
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
| Package hashes | every downloaded package matches its hash in `uv.lock` | local, CI | `uv sync --locked` (stops on a mismatch) |
| Dependency audit | every locked package (runtime and dev tools, every platform) against PyPI and OSV | local, CI, weekly | `sh scripts/audit-dependencies.sh` after `uv sync --locked`; container command in the README section *Dependency audit* |
| Evaluation | the 50 questions, kept apart from development ([[Evaluation Strategy]]) | later (Phase 5) | — |

- `--build` rebuilds the test image, so the integration tests are always the current ones.
- The `test` service sets `REQUIRE_INTEGRATION=1`. Without a database, the run **fails** instead of skipping, so a green run always means that the integration tests really ran.
- ⚠️ **On the Consumentenbond laptop** a local Python environment does not run. Microsoft Defender Exploit Guard, an IT rule, blocks the new `python.exe` in a venv. We do not work around the rule. Run lint and unit tests in a Linux container instead ([[Deployment and Docker Setup#Lint and unit tests without a local Python]]). CI uses the normal `uv` commands from the table.

Never use the evaluation set to make a test pass ([[Way of Working#Research discipline ✅]]).

### TDD by kind of task
Decided by Yasin on 2026-12-03. The kind of task decides how much testing it needs.

| Kind of task | Examples | How to test |
|---|---|---|
| **Core logic** | chunking, versions, citations, the API | TDD with unit tests and fakes for the ports. The red commit comes before the green commit. |
| **Adapter** | pgvector, bge-m3, Claude | One integration test per adapter, against the real container. TDD may happen at this level. |
| **Infra or CI** | Docker, CI, scripts | One smoke or integration test is enough. No extensive guard tests or mutations. |
| **Experiment** | the choice of a model or a prompt | First a spike without TDD, recorded in the experiment log ([[TPL Experiment Log]]). Afterwards, tests for what stays. |
| **Answer quality** | correct, complete, grounded answers | Only through the evaluation set ([[Evaluation Strategy]]), never through unit tests. |

### Tests for behaviour that already exists (prove them with a mutation)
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
| **Dependency audit** | `uv sync --locked` (verifies the hashes), then `scripts/audit-dependencies.sh`: `pip-audit` on every locked package, against PyPI and against OSV. A known vulnerability fails it. The weekly run finds new vulnerabilities without a code change |
| **Docker Compose and integration tests** | builds the images, starts the stack, smoke-tests `/health`, runs the integration tests (these fail instead of skipping) |

`main` is **protected** (since YAS-70):
- changes arrive only through a pull request
- all three checks must be green, on a branch that is up to date with `main`
- no force push and no deletion
- this also applies to admins

Rules that keep the protection honest (`test_ci_pipeline.py` guards them):
- **Never rename a job.** The job names are the required checks, so a renamed job never reports and the PR waits forever.
- **No job-level `if`.** GitHub counts a skipped required check as passed ([GitHub docs](https://docs.github.com/en/actions/writing-workflows/choosing-when-your-workflow-runs/using-conditions-to-control-job-execution)).
- **A step `if` may only be `failure()` or `always()`.**
- **No `continue-on-error`, and no `||` in a run line.**
- **`shell: bash`** is set explicitly. GitHub then adds `-o pipefail`, so a failure inside a pipe fails the step.

**Accepting a vulnerability that has no fix yet.** Every PR stays red until it is handled, because the protection also applies to admins. Yasin decides, and records it in the [[Risk Register]] with the vulnerability ID. Then `--ignore-vuln <ID>` goes into `scripts/audit-dependencies.sh`, with a comment. A test fails if the ID is missing from the Risk Register.

**The weekly run.** GitHub turns off scheduled workflows in a public repository after 60 days without activity. After a quiet period, check under Actions → CI that the workflow is still enabled.

**What the audit does not cover:**
- `uv` itself and the build backend `uv_build`
- the GitHub Actions (pinned by tag, not by commit SHA)
- the Docker base images

These are follow-ups in [[YAS-70 CI package vulnerability audit and protected main]].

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
| 1b | YAS-70 | CI: package vulnerability audit and protected `main` (asked for by Yasin on 2026-12-03) | #1 ✅ | ✅ Done (2026-12-03) |
| 1c | YAS-71 | Faster checks: one check script (`scripts/check.sh`) and cached runs; speed comes before YAS-38 (Yasin, 2026-12-03) | #1b ✅ | 🛠️ In Progress |
| 1d | YAS-72 | Vault: one place per fact (task evidence only in the task notes) | #1b ✅ | ⏭️ Next |
| 2 | YAS-38 | Embedding service in Docker (bge-m3) and the EmbeddingModel adapter; the model is cached in a named volume | #1c; provisional model **bge-m3** chosen on 2026-12-03 ([[ADR-004 Embedding Model]]) | ⏳ |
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
The full detail of each task (decisions, evidence, reviews, lessons) is in its task note: [[Tasks Index]].
| Date | Task | Result | Commits |
|---|---|---|---|
| 2026-12-03 | YAS-36 (part) | uv 0.13.12 and Python 3.12.16 installed with uv | — |
| 2026-12-03 | YAS-37 | **Red:** all 25 unit tests failed before the code existed. 18 failed and 7 could not be imported. The commit message says "22", which is a counting error. **Green:** 25 unit tests and 4 integration tests pass and `ruff` is clean. The stack starts with `docker compose up -d --build --wait`; `/health` is `ok`, or `503` with the database stopped. A Defender rule blocks a local venv, so lint and tests ran in a container. | `d7618aa` (red) · `ac72574` (green) |
| 2026-12-03 | YAS-37, review 1 | **APPROVE** with 5 SHOULD FIX points, all fixed in this task. **Red:** 7 new tests failed. **Green:** 32 unit tests and 4 integration tests pass. The app refuses to start without a valid `DATABASE_URL`; the engine is released at shutdown. Required integration tests fail instead of skipping (`REQUIRE_INTEGRATION=1`). The test image is rebuilt (`--build`). Stricter setup tests caught 7 of 7 mutations (review 1 found 5 that survived); see [[#Mutation evidence for YAS-37]]. | `aab16ae` (red) · `fa401e1` (green) |
| 2026-12-03 | YAS-37, review 2 | **APPROVE**, with 2 SHOULD FIX points that are now fixed. Review 2 also confirmed that the 5 points from review 1 are fixed, using a clean-machine run (`git archive`, `--no-cache`, `--pull`). **Red:** 1 new test failed (`.dockerignore` must cover subfolders). **Green:** `.dockerignore` uses `**/` patterns, so the host `__pycache__` is no longer in the image. The non-root check also catches `USER 0:0`. Old command hints, the password wording and the Testcontainers line are corrected. | `576de54` (red) · `5bcc676` (green) |
| 2026-12-03 | YAS-37, review 3 (focused on the review-2 fixes) | **APPROVE**, with no blockers and no SHOULD FIX points. The reviewer re-ran all 9 mutations (all killed) and a throwaway test build: 17 unwanted paths reached the image before the fix and 0 after. **Merged** into `main` and pushed. The GitHub Actions run 47123297269 is **green** for both jobs. Linear YAS-37 is **Done**. | `6010399` (merge) |
| 2026-12-03 | YAS-70 | **Red:** 5 new tests failed (lock check, audit job, weekly and on-demand triggers, `pip-audit` as a dev dependency, README). 1 regression guard passed from the start (no step may pass silently); it is proven by mutation instead. **Green:** 39 unit tests pass, `ruff` is clean, `uv lock --check` is OK and `pip-audit` finds no known vulnerabilities in the locked packages. 8 of 8 CI mutations killed; see [[#Mutation evidence for YAS-70]]. | `1d4ff68` (red) · `af4a261` (green) |
| 2026-12-03 | YAS-70, self-check against the acceptance criteria | The criteria name **PyPI and OSV**; the audit asked only OSV. **Red:** 1 new test failed (`test_dependency_audit_asks_both_pypi_and_osv`). **Green:** the audit job runs `pip-audit` against PyPI and against OSV. 40 unit tests pass and both audits find no known vulnerabilities. 11 of 11 CI mutations killed. PR [#1](https://github.com/Yasin-Horani-CB/vraag-het-sam/pull/1) is open. (The first version of this row said that the PyPI audit checks the hashes. Review 1 proved that wrong.) | `ceef010` (red) · `21e0340` (green) |
| 2026-12-03 | YAS-70, review 1 | **REQUEST CHANGES:** 1 MUST FIX, 4 SHOULD FIX, 7 NITs; the planned branch protection was judged correct. One fix round followed.<br>**Red:** 8 new tests failed.<br>**Green:** one script, `scripts/audit-dependencies.sh`, now serves CI and local runs. A test runs it with a fake `uv`. The changes:<br>- all 59 locked packages are audited (before: 57, because win32 markers were skipped)<br>- any failure fails the script<br>- `uv sync --locked` is documented as the hash check, proven with a tampered `uv.lock` ("Hash mismatch", exit 1)<br>- the workflow guard now rejects job-level `if`, step `if` other than `failure()`/`always()`, `\|\|`, a missing `shell: bash`, and renamed jobs<br>- README container command; the process for accepting a vulnerability with no fix<br>- the [[#Before review]] checklist and the one-fix-round rule<br>Result: 45 unit tests pass; 28 of 28 bypass mutations killed. | `19c3b46` (red) · green: see the PR |
| 2026-12-03 | YAS-70, re-review 1 and merge | Re-review 1 was sorted under the review rules of 2026-12-03: no real bug and no missed acceptance criterion. **Merged** with Yasin's approval. `main` is protected and auto-merge is on, both checked with `GET`. Linear YAS-70 is **Done**. Details: [[YAS-70 CI package vulnerability audit and protected main]]. | `4f57b8a` (merge) |

### Mutation evidence for YAS-70
These are the obvious bypasses of each guard, applied in a throwaway copy inside a container. Each run starts with a passing baseline, and the script checks that each mutation really changed its file. The script `mutate-ci.sh` is in the task's Linear comments. Result: **28 of 28 killed**.

Test names below are short for `test_ci_pipeline.py::test_…`.

| # | Bypass (deliberate fault) | Caught by | Result |
|---|---|---|---|
| 1–2 | Unit-test step ends with `\|\| true` or `\|\| echo failed` | `no_ci_job_or_step_can_be_skipped_or_pass_silently` | killed |
| 3–4 | `continue-on-error: true` on the audit step or the audit job | same test | killed |
| 5–6 | Unit-test step `if: false` or `if: ${{ 1 == 2 }}` | same test | killed |
| 7 | Audit job `if: ${{ false }}` | same test | killed |
| 8–9 | Job `if` on `github.event_name` (skipped on PRs, or skipped on the weekly run) | same test | killed |
| 10 | `shell: bash` removed (no pipefail) | same test | killed |
| 11 | Audit job renamed | `ci_jobs_are_exactly_the_checks_that_protect_main` | killed |
| 12 | `uv lock --check` only in a shell comment | `ci_checks_that_the_lock_file_matches_pyproject` | killed |
| 13–14 | Yearly cron; schedule removed | `dependency_audit_also_runs_weekly_and_on_demand` | killed |
| 15–16 | Audit script not run; `uv sync` without `--locked` | `dependency_audit_job_verifies_hashes_then_runs_the_audit_script` | killed |
| 17–19 | Script: `pip-audit … \|\| true`; `… \| tee log`; `set -e` removed | `audit_script_fails_when_an_audit_finds_something` | killed |
| 20–26 | Script: `--dry-run`; markers kept; `-r /dev/null`; only OSV; `--no-emit-package`; no `--all-groups`; no `--strict` | `audit_script_asks_pypi_and_osv_about_every_locked_package` | killed |
| 27 | `--ignore-vuln` with an ID that is not in the Risk Register | `audit_script_ignores_only_vulnerabilities_listed_in_the_risk_register` | killed |
| 28 | Container audit command removed from the README | `readme_shows_a_copy_paste_container_command_for_the_audit` | killed |

Proof of the hash claim: `uv sync --locked` with every hash in a copy of `uv.lock` replaced stops with "Hash mismatch for `ruff==0.17.6`", exit 1.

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
