---
type: finding
tags: [findings, open-questions]
updated: 2026-12-03
---
# Open Questions and Gaps
Up: [[First Run Summary]]

## Missing inputs
- ❗ **No source code.** Re-run the reverse-engineering (code style, layers, risks, guideline code) when a repository exists
- The older instruction file (`README.md.md`) also asks to "learn the code style and practices". This cannot be done without code
- Personal and contact fields in the plan are empty (client, mentor, assessors)

## Project questions (mostly phase 1)
| # | Question | Affects |
|---|---|---|
| Q1 | How many HR documents, of what size, formats and versioning? | [[HR Knowledge Sources]], [[ADR-003 Storage and Vector Search]] |
| Q2 | Which Claude model/tier and which access route (API key, cloud provider)? | [[ADR-000 Claude as Generation Model]] |
| Q3 | Which authentication is available for internal apps (SSO)? | [[Cross-Cutting - Security and Guardrails#Access control]] |
| Q4 | Which languages/stack does the future maintenance team know? | [[ADR-001 Programming Language]] |
| Q5 | Where will the test environment run (on-prem, cloud)? | [[ADR-002 Application Architecture]] |
| Q6 | What are the final target values and the rubric? | [[Goals and Acceptance Criteria]] |
| Q7 | What is the log retention and privacy policy for questions? | [[Cross-Cutting - Security and Guardrails#Data protection]] |
| Q8 | What are the volumes for the growth scenarios? | [[Growth Scenarios and Load Tests]] |
| Q9 | Who are the admins who maintain the documents after handover? | [[Flow - Document Lifecycle]] |
| Q10 | What is the exact insufficient-information wording, and the retrieval score threshold? (Set during the experiments) | [[Layer - Answer Generation]], [[Layer - Retrieval]] |
| Q11 | Should the default Obsidian notes `Welcome.md` and `create a link.md` be removed? (The first run could not delete them) | vault hygiene |
