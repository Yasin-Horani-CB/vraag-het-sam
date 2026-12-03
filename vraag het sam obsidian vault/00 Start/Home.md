---
type: moc
tags: [moc, entrypoint]
updated: 2026-12-03
---
# Home — Vraag het Sam knowledge vault

> **Start here.** This vault holds the knowledge for the **Vraag het Sam HR RAG backend** (a Consumentenbond graduation project, Feb–Jul 2027).
> **Status (2026-12-03): only the project skeleton exists** (YAS-37: FastAPI `/health`, Docker Compose, tests, CI; YAS-70: dependency audit and protected `main`, see [[Implementation Plan#CI pipeline and the protected main branch]]). No RAG logic yet. Everything else under architecture describes the *planned* system as derived from [[Source Documents|the source documents]]. Each note says whether it is ✅ decided, 🟡 proposed or ❓ open. Layer notes that have code contain a **Code map**. Progress: [[Implementation Plan#Task order]]. Where a task stands, and how to resume it in a new session: [[Tasks Index]].

AI agents: read [[Agent Navigation Guide]] first (conventions, how to route a question).

## Map of content
| Area | Entry note | Answers questions like… |
|---|---|---|
| Project | [[Project Overview]] | What is being built, why, by when? |
| Building it | [[Implementation Plan]] | How is each task built (TDD, review, push)? Which task is next? |
| Domain | [[Vraag het Sam]] · [[Glossary]] | Who is Mens & Werk? What is RAG? What HR content is in scope? |
| Architecture | [[Target Architecture Overview]] | Which layers exist, what does each do, how do they connect? |
| Running it | [[Deployment and Docker Setup]] | How do I start the backend and database with Docker? Which settings exist? |
| Diagrams | [[Project Diagrams]] | System context, components, flows, Kanban workflow, timeline — all in one place |
| Flows | [[Flow - Query]] · [[Flow - Document Lifecycle]] | What happens when a user asks a question or a document is replaced? |
| Decisions | [[Decision Log]] | Java or Python? Monolith or services? Which database? |
| Evaluation | [[Evaluation Strategy]] | How is answer quality measured? What counts as acceptance? |
| Templates | [[Templates Index]] | Scaffolding for ADRs, experiments, components, endpoints, code layout |
| Education | [[Graduation Context]] · [[Professional Tasks Mapping]] | Which HBO-ICT professional tasks are covered, and by which product? |
| Findings | [[First Run Summary]] · [[Risk Register]] · [[Open Questions and Gaps]] | Highest risks, recommended skills/agents, unknowns |

## Fast facts
- Product: backend MVP of **Vraag het Sam**, an internal chatbot for employees, accessed through intranet *Sam* → [[Vraag het Sam]]
- First customer and content owner: **Mens & Werk** (HR) → [[Mens en Werk]]
- LLM: **Claude**, fixed as a constraint (the exact model/tier and access route are still open) → [[ADR-000 Claude as Generation Model]]
- Decided: **Python + FastAPI** ([[ADR-001 Programming Language]]), **Docker** ([[ADR-005 Containerisation with Docker]]), **PDF** sources
- Open: architecture ([[ADR-002 Application Architecture]]), storage ([[ADR-003 Storage and Vector Search]]), embeddings ([[ADR-004 Embedding Model]])
- Deadlines: start 2027-02-08 · direction fixed by 2027-04-09 · MVP + dossier 2027-06-11 · hand-in 2027-06-14 13:00 → [[Phasing and Timeline]]
- Acceptance: ≥50 questions, ≥90 % of 40 answerable correct, 10 unanswerable → "insufficient information" → [[Goals and Acceptance Criteria]]
