---
type: layer
layer: L4
tags: [architecture, layer, storage, database]
status: open
updated: 2026-12-03
---
# Layer - Storage (L4)
Up: [[Target Architecture Overview#Layers]] · Decision: [[ADR-003 Storage and Vector Search]]

## Responsibility
Store **source documents, versions, passages, metadata and vectors** consistently, and support **update, deletion, backup/restore and growth** (AP §4).

## Logical data model 💡
```mermaid
erDiagram
  SOURCE_DOCUMENT ||--o{ DOCUMENT_VERSION : has
  DOCUMENT_VERSION ||--o{ PASSAGE : split_into
  PASSAGE ||--|| EMBEDDING : has
  ANSWER_LOG }o--o{ PASSAGE : cites
  SOURCE_DOCUMENT { uuid id string title string owner string domain string source_location }
  DOCUMENT_VERSION { uuid id string version date effective_date enum status string content_hash }
  PASSAGE { uuid id int ordinal string heading_path int page text text int token_count }
  EMBEDDING { uuid passage_id string model_id int dims vector v }
  ANSWER_LOG { uuid id text question text answer json citations string model string prompt_version json retrieval_settings int latency_ms int tokens bool insufficient_info }
```
- `domain` (e.g. `HR`) exists from day one to support other knowledge domains later → [[Growth and Extensibility]]
- `status`: `processing | active | superseded | deleted`

## Options under comparison ✅
1. **Relational DB with vector search** (💡 e.g. PostgreSQL + pgvector)
2. **Specialised vector store**, combined with other storage if needed (💡 e.g. Qdrant, Weaviate, OpenSearch)

Criteria (AP §4): search quality, **metadata filters**, indexing time, **updates and deletion**, management, **recovery**, cost, growth.

## Invariants 💡
- Retrieval may only return passages whose version is `active`.
- Deleting a document removes or disables its passages **and** vectors in one operation. In option 2 this is a cross-store consistency risk → [[Risk Register]] (R-05)

## Code map ✅ (built in YAS-37)
Only the connection exists so far. The tables and the `PassageStore` come with YAS-55 and YAS-56.

| What | Where |
|---|---|
| Engine factory for PostgreSQL (psycopg 3, SQLAlchemy Core, 3 s connect timeout, `pool_pre_ping`) | `vraag het sam/src/vraaghetsam/adapters/store/database.py` |
| `DatabaseProbe` port (`is_available()`) | `ports/protocols.py` |
| `SqlAlchemyDatabaseProbe`: runs `SELECT 1`, logs only the error type | `adapters/store/database_probe.py` |
| The `vector` extension is created on the first start of an empty database volume | `vraag het sam/docker/db/init/001-extensions.sql` |
| Database image: `pgvector/pgvector:0.8.7-pg17` (PostgreSQL 17.12, pgvector 0.8.7) | `docker-compose.yml` |

🟡 The prototype uses pgvector provisionally. This is **not** the decision of [[ADR-003 Storage and Vector Search]]. Experiment E3 (YAS-49) still compares it with Chroma. Because the code reaches the database only through ports, a change stays cheap.
Tests: `tests/integration/test_database.py`.
