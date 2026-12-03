---
type: project
tags: [project, process]
updated: 2026-12-03
---
# Way of Working
Up: [[Project Overview]] · Source: AP §4

## Scrum + Kanban ✅
- **2-week sprints** with a sprint goal, Sprint Planning, Review and Retrospective (Scrum Guide 2020)
- Product Backlog and Sprint Backlog link work to **acceptance criteria**
- Kanban columns: the **standard Linear workflow** (decided 2026-12-03): **Backlog → Todo → In Progress → In Review → Done** (plus Canceled and Duplicate)
  - **Backlog:** not planned in a sprint yet
  - **Todo:** planned for this sprint, not started
  - **In Progress:** being implemented
  - **In Review:** pull request open; review and tests running
  - **Done:** merged into main
- Rule: when a review or test is **not OK**, the task goes back to **In Progress**. Leave a comment with what must change
- WIP limit for the individual contribution: **max 1 in In Progress, 1 in In Review**. Track blockers and lead times (Kanban Guide for Scrum Teams, 2021)
- Sprints = Linear **cycles** of 2 weeks, starting on Mondays
- Roles, daily sync and capacity are adjusted to part-time work
- Template: [[TPL Sprint]]
- **Issue tracker:** Linear workspace `vraag-het-sam`, team **YAS**: https://linear.app/vraag-het-sam/team/YAS/overview (reach it through the Linear MCP `linear-server`)

## Test-driven development ✅ (decided 2026-12-03)
- Build each Linear task in the loop **red → green → refactor → update the vault → pull request and independent review → merge → next task**
- A new test must **fail** before the code exists. A test that passes before the code exists is a wrong test. How much testing a task needs depends on its kind: core logic, adapter, infra or CI, experiment, or answer quality ([[Implementation Plan#TDD by kind of task]])
- A fresh agent reviews each task against its acceptance criteria and runs everything again before anything is merged. It sorts each finding itself: only a real bug or a missed criterion is MUST FIX or SHOULD FIX, and everything else is a follow-up. **At most one re-review per task**
- `main` is protected (since YAS-70): every change arrives through a pull request, and only when the three CI checks are green (lint and unit tests, dependency audit, Docker Compose and integration tests)
- Claude opens the pull request for each task. Claude merges it only when no MUST FIX or SHOULD FIX is open and CI is green
- Before every review, Claude runs the *Before review* checklist itself ([[Implementation Plan#Before review]])
- Full loop, review rules, Definition of Done and task order: [[Implementation Plan]]

## Pace and status
✅ Decided by Yasin on 2026-12-03.
- **No idle waiting.** While CI or the review of task N runs, Claude starts task N+1 locally: the branch, the task note and the red tests. The WIP limit still holds: at most 1 task In Progress and 1 In Review. Claude pushes N+1 only after N is merged. If N goes back to In Progress for its fix round, N+1 pauses: it goes back to Todo (its local branch stays) until N is In Review again.
- **One place for the status.** At every step, Claude updates **Resume here** in the task note and the active task in the [[Tasks Index]]. At each milestone, Claude sends Yasin one short line in Dutch: pushed, CI green or red, the review verdict, merged.
- **Timebox.** If a task takes longer than one work session, or a real bug is left after the re-review, Claude stops. Claude tells Yasin in three sentences what is going on, and asks what Yasin wants.
- **Small tasks.** A pull request stays small: as a guide, under about 300 lines of diff, the lock file not counted. A bigger task is split in Linear first.
- **Speed first.** The task that adds one check script and cached runs (YAS-71) comes before YAS-38. YAS-38 also caches the bge-m3 model in a named volume. Each of these tasks notes the time before and after.
- **Proof in proportion to the risk.** Mutations are used only for the core of a task. We guard against mistakes, not against someone who deliberately changes our own CI.

## Requirements
- Prioritised with **MoSCoW** → [[TPL Requirement]]
- Tests are linked to requirements (ISTQB CTFL 4.0.1) → [[TPL Test Case]]

## Research discipline ✅
- Compare on the same approved HR sources, development questions and **criteria (and weights) fixed beforehand**
- Change **one factor per experiment** and record the other settings, **including the Claude version**
- Measure search quality, response time, error behaviour, cost and the **effort to make a change**
- Results go into a **comparison matrix**. Deviations and missing data stay visible
- The final evaluation set stays **separate** from the development questions
→ [[Experiment Protocol]] · [[TPL Experiment Log]] · [[TPL Comparison Matrix]]

## Decisions
- **ADRs** (Nygard, 2011): context, alternatives, chosen direction, status, positive and negative consequences → [[TPL ADR]]
- Trade-offs are discussed with the client in reviews

## Use of generative AI ✅
Generative AI may support code suggestions and test questions. **Verification and relevant use are recorded** (AP §4). 💡 Record this in [[TPL Experiment Log]] or in the PR description.
