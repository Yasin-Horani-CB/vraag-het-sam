---
type: finding
tags: [findings, risks]
updated: 2026-12-03
---
# Risk Register
Up: [[First Run Summary]]
Likelihood/Impact: H/M/L. "Area" = where the risk will live in the code.

| ID | Risk | Area | L | I | Why | Mitigation |
|---|---|---|---|---|---|---|
| R-01 | Hallucinated or ungrounded answers; missing "insufficient info" | [[Layer - Answer Generation]] | H | H | The core acceptance criterion (≥ 90 %, 10 unanswerable); LLMs tend to answer anyway | Threshold short-circuit, strict prompt, output validation, eval set |
| R-02 | Citations to wrong, invented or **superseded** sources | [[Layer - Citations]] | M | H | "Every answer cites a current source" is a hard criterion | Only supplied ids, a version check at response time |
| R-03 | Prompt injection (direct and indirect) | [[Cross-Cutting - Security and Guardrails]] | M | H | Explicitly tested (OWASP LLM01) | Delimiting, no tools, admin-only upload, tests RS-09..11 |
| R-04 | Poor retrieval on **Dutch** HR text (exact terms, abbreviations) | [[Layer - Retrieval]], [[ADR-004 Embedding Model]] | M | H | Retrieval errors cap the answer quality | Hybrid search, recall@k measurement, compare embedding models |
| R-05 | Stale or orphaned vectors: Replace/delete leaves old passages retrievable | [[Flow - Document Lifecycle]], [[Layer - Storage]] | M | H | Cross-store consistency, especially with a separate vector DB | Status-filtered retrieval, atomic activation, orphan checks, RS-05/06 |
| R-06 | Phase 1 slips (HR sources, needs, targets late) | [[Mens en Werk]] | M | H | Everything downstream depends on the sources and the rubric | Confirm at start; start with a small source set |
| R-07 | Part-time capacity vs scope | [[Phasing and Timeline]] | H | M | 4 research tracks + MVP + pilot in ~4 months | The plan's rule: a small working chain first; not every combination built |
| R-08 | Java/Python bias or an unfair comparison | [[ADR-001 Programming Language]] | M | M | The plan warns against choosing on familiarity | An equivalent task, fixed weights |
| R-09 | Evaluation leakage (tuning on the eval questions) | [[Evaluation Question Set]] | M | H | Invalidates the ≥ 90 % claim | Separate sets; the final set is held back |
| R-10 | Claude access, cost, rate limits, version drift | [[ADR-000 Claude as Generation Model]] | L | M | A dependency; reproducibility needs a pinned version | Pin the model, log it, budget alerts |
| R-11 | Personal data in user questions or logs | [[Cross-Cutting - Security and Guardrails#Data protection]] | M | M | The MVP data is non-sensitive, but questions may not be | Log retention policy, minimisation |
| R-12 | Over-engineering (microservices) | [[ADR-002 Application Architecture]] | M | M | The plan demands demonstrable benefit | A modular monolith with clean ports |
