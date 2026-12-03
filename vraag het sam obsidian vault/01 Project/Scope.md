---
type: project
tags: [project, scope]
updated: 2026-12-03
---
# Scope
Up: [[Project Overview]] · Source: AP §1, §2

## In scope (MVP) ✅
- **General, non-sensitive HR documents** selected with [[Mens en Werk]] → [[HR Knowledge Sources]]
- Document processing → [[Layer - Document Ingestion]], [[Layer - Chunking and Indexing]]
- Search → [[Layer - Retrieval]]
- Claude integration → [[Layer - Answer Generation]]
- Source citations → [[Layer - Citations]]
- Backend interfaces (API) → [[Layer - Backend API]]
- Tests → [[Evaluation Strategy]]
- A simple test interface for the pilot → [[Layer - Test Interface]]
- Basic security: access control on the internal backend, input validation, source use, error handling → [[Cross-Cutting - Security and Guardrails]]

## Out of scope (MVP) ✅
- Extensive frontend development, **full integration into intranet Sam**
- Strategy documents and other knowledge domains (possible later)
- **Personnel files and salary data** (sensitive)
- A fine-grained permission model for future sensitive data
- Automatic **SharePoint** connectors
- The *Consumentengids* archive
- Live connections through **MCP** (Model Context Protocol), for example to **Holaspirit**

## Scope rule under pressure ✅
With limited capacity, **a small, working HR chain gets priority** (AP §4). The architecture must *allow* extension without building future features now. → [[Growth and Extensibility]]
