---
type: moc
tags: [evaluation, testing, moc]
updated: 2026-12-03
---
# Evaluation Strategy
Up: [[Home]] · Criteria: [[Goals and Acceptance Criteria]] · Research sub-question 5

## Building blocks
| Block | What | Note |
|---|---|---|
| Baseline (*nulmeting*) | Current search time and pain points, before the MVP (phase 1) | [[#Baseline]] |
| Development questions | Used for tuning and experiments | [[Experiment Protocol]] |
| **Evaluation set** (≥ 50) | 40 answerable + 10 unanswerable; **kept separate** from the development questions | [[Evaluation Question Set]] |
| Reliability/security tests (≥ 10) | Input validation, missing sources, outages, prompt injection | [[Reliability and Security Tests]] |
| Automated tests | Unit/integration tests linked to requirements (ISTQB) | [[TPL Test Case]] |
| Pilot | User tests in phase 4 (17–28 May) | [[#Pilot]] |
| Growth scenarios | Load tests and capacity analysis | [[Growth Scenarios and Load Tests]] |

## Baseline
Measure how long employees now take to find HR answers (e-mail, colleagues, intranet) and what the pain points are. The pilot compares against it (time saved) (AP §2, §4).

## Metrics
- **Answer correctness and completeness** (rubric), target ≥ 90 % of 40 → assessed by Mens & Werk, with a second assessor on a sample and disputes
- **Insufficient-info behaviour** on the 10 unanswerable questions
- **Citation validity**: every substantive answer cites a current source
- 💡 **Retrieval recall@k** (is the gold passage in the top-k?), to tell search errors from generation errors
- **Response time** (p50/p95), **cost** per question, **error behaviour**
- **Search time** for the user, compared with the baseline
- Effort to make a change (in experiments)

## Pilot
Phase 4, 17–28 May 2027: real HR tasks, quality, search time, cost, growth scenarios (AP §4). The decision to start the pilot is taken at the end of phase 3.

## Reproducibility ✅
Record the source versions and all settings (model version, prompt version, retrieval params) for every evaluation run → [[Cross-Cutting - Observability and Cost]]
