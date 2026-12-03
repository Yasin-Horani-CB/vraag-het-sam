---
type: layer
layer: L1
tags: [architecture, layer, ingestion]
status: planned
updated: 2026-12-03
---
# Layer - Document Ingestion (L1)
Up: [[Target Architecture Overview#Layers]] · Flow: [[Flow - Document Lifecycle]]

## Responsibility
Take an HR document from an admin, **validate** it, **extract text with structure** (headings, pages, sections), attach **metadata and version**, and hand it to [[Layer - Chunking and Indexing]].

## Inputs → outputs
- In: a file plus metadata (title, owner, version/effective date, source location) → [[TPL Source Document Record]]
- Out: a `SourceDocument` (id, version, status = `processing`) with normalised `sections[]` (text, heading path, page)

## Interfaces 💡
- `DocumentParser` port: one adapter per format (PDF, DOCX, HTML…). The formats are ❓ until phase 1 → [[HR Knowledge Sources]]
- Called by: the admin endpoints in [[Layer - Backend API#Admin endpoints]]
- Writes to: [[Layer - Storage]]

## Rules ✅/💡
- ✅ Only **selected, non-sensitive** HR documents (AP §1). 💡 Admin-only; no end-user upload.
- ✅ An admin must be able to **add, replace and delete** a document (AP §3).
- 💡 Reject unknown formats, empty extractions and duplicates (content hash).
- 💡 Ingestion runs offline and asynchronously. It must never block the question path.
- 💡 Treat document text as **untrusted** (indirect prompt injection) → [[Cross-Cutting - Security and Guardrails#Indirect injection]]

## Open
❓ Manual upload vs folder sync (SharePoint automation is out of scope) · ❓ Table and image handling in HR PDFs

## Test focus
Parsing correctness per format, metadata completeness, the replace/delete paths → [[Reliability and Security Tests]]
