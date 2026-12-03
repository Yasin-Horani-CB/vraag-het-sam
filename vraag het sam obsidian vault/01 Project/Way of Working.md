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
- Kanban columns: **To do → In progress → Review/test → Done**
- WIP limit for the individual contribution: **max 1 in progress, 1 in review/test**. Track blockers and lead times (Kanban Guide for Scrum Teams, 2021)
- Roles, daily sync and capacity are adjusted to part-time work
- Template: [[TPL Sprint]]
- **Issue tracker:** Linear workspace `vraag-het-sam`, team **YAS**: https://linear.app/vraag-het-sam/team/YAS/overview (reach it through the Linear MCP `linear-server`)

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
