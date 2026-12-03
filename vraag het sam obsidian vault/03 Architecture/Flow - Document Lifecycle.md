---
type: flow
tags: [architecture, flow, ingestion, admin]
status: planned
updated: 2026-12-03
---
# Flow - Document Lifecycle (write path)
Up: [[Target Architecture Overview#How the layers connect]]
✅ Requirement: an admin can **add, replace or delete** a document (AP §3). Only **current** sources may be cited.

## Add
1. Admin `POST /documents` with the file + metadata → [[Layer - Backend API#Admin endpoints]]
2. [[Layer - Document Ingestion]] validates and parses → `DOCUMENT_VERSION(status=processing)`
3. [[Layer - Chunking and Indexing]] creates passages → [[Layer - Embedding]] → [[Layer - Storage]]
4. All passages are stored → the version becomes `active`

## Replace
1. Admin `PUT /documents/{id}` with the new file → the new version is `processing`
2. Steps 2–3 as in Add
3. **Atomic switch:** the new version becomes `active` and the old one `superseded` (its passages are excluded from retrieval)
4. 💡 Keep superseded versions for audit and reproducing evaluations (AP §3 "record source versions")

### What stops an old version from being cited
1. Retrieval filters on `status=active` → [[Layer - Retrieval#Steps 💡]]
2. The citation check at response time (💡) → [[Layer - Citations#Rules]]
3. Verified by test RS-06 (stale source) and RS-05 (deleted doc) → [[Reliability and Security Tests#Starter set 💡]]

## Delete
1. Admin `DELETE /documents/{id}`
2. Mark it `deleted` → exclude it from retrieval at once → hard-delete the passages **and vectors** (sync or async job)
3. Verify there are no orphaned vectors → [[Risk Register]] (R-05)

## Re-index
Needed when the embedding model or chunking strategy changes → re-process all active versions; switch atomically per document or per index → [[ADR-004 Embedding Model]]
