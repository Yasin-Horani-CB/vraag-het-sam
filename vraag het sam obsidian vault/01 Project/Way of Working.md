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
- Build one Linear task at a time, in the loop **red → green → refactor → update the vault → pull request and independent review → merge → wait for "next"**
- A new test must **fail** before the code exists. A test that passes before the code exists is a wrong test
- A fresh agent reviews each task and runs the tests again before anything is merged
- `main` is protected (since YAS-70): every change arrives through a pull request, and only when the three CI checks are green (lint and unit tests, dependency audit, Docker Compose and integration tests)
- Claude opens the pull request for each task. Claude merges it only after the independent review approves and CI is green
- Before every review, Claude runs the *Before review* checklist itself. Each review gets one fix round, and then one focused re-review ([[Implementation Plan#Before review]])
- Full loop, Definition of Done and task order: [[Implementation Plan]]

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
