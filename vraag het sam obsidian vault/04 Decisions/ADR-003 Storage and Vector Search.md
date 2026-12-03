---
type: adr
id: ADR-003
status: open
tags: [decisions, adr, database]
updated: 2026-12-03
---
# ADR-003 Storage and Vector Search
Up: [[Decision Log]] · Layer: [[Layer - Storage]] · Research sub-question 4

## Context ✅
Store and update **source documents, passages, metadata, versions and vectors** (AP §4).

## Options ✅
1. **Relational storage with vector search** (💡 PostgreSQL + pgvector)
2. **Specialised vector store**, combined with other storage if needed (💡 Qdrant / Weaviate / OpenSearch + Postgres)

## Criteria ✅
Search quality · metadata filters · indexing time · updates and deletion · management · recovery (backup/restore) · cost · growth

## Considerations 💡
- Option 1: one store means transactional consistency for version switches and deletes, and a familiar ops model. Possible limits at very large scale.
- Option 2: strong ANN performance and features, but **cross-store consistency** and a second system to operate.
- At the expected HR volume (❓ phase 1) both will perform. The update/delete and management criteria probably decide.

## Decision
❓ Pending (2027-04-09)

## Provisional use in the prototype 🟡
Since 2026-12-03 the Docker setup runs `pgvector/pgvector:0.8.7-pg17` so that the prototype tasks (YAS-37 to YAS-39) can start. This is a working assumption, **not** the decision. E3 and this ADR still decide, and the code stays behind ports so that a change remains cheap ([[Layer - Storage#Code map ✅ (built in YAS-37)]]).
