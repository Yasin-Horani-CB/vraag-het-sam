---
type: moc
tags: [decisions, adr, moc]
updated: 2026-12-03
---
# Decision Log
Up: [[Home]] · Template: [[TPL ADR]] · Method: [[Way of Working#Decisions]]

The preferred direction must be fixed by **2027-04-09** (AP §4) → [[Phasing and Timeline#Hard gates]]

| ADR | Title | Status | Deadline |
|---|---|---|---|
| [[ADR-000 Claude as Generation Model]] | Claude generates the answers | ✅ Accepted (constraint) | — |
| [[ADR-001 Programming Language]] | Java vs Python → **Python + FastAPI** | ✅ Accepted 2026-12-03 (rationale to be recorded) | 2027-04-09 |
| [[ADR-002 Application Architecture]] | Modular application vs separate services | ❓ Open | 2027-04-09 |
| [[ADR-003 Storage and Vector Search]] | Relational + vector vs specialised vector store | ❓ Open | 2027-04-09 |
| [[ADR-004 Embedding Model]] | Which embedding model | ❓ Open | 💡 no deadline in the source; suggested 2027-04-09 together with ADR-003 |
| [[ADR-005 Containerisation with Docker]] | Run the backend and database with Docker / Docker Compose | ✅ Accepted 2026-12-03 | — |

Rules: ≥ 2 options per decision (Java/Python; ≥ 2 architectures; ≥ 2 storage options). Not every combination is fully built (AP §4).
