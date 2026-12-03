---
type: adr
id: ADR-004
status: open
tags: [decisions, adr, embedding]
updated: 2026-12-03
---
# ADR-004 Embedding Model
Up: [[Decision Log]] · Layer: [[Layer - Embedding]]

## Context ✅
"The embedding model is also assessed separately. Claude is fixed for answer generation; embeddings have a different function in the search chain" (AP §4).

## Options 💡
- A hosted embedding API (e.g. Voyage AI, referenced in Anthropic's embeddings docs; OpenAI; Cohere multilingual)
- A self-hosted multilingual open model (e.g. the e5 / bge-m3 family)

## Criteria 💡
**Dutch** retrieval quality on the development questions · cost per 1M tokens · latency · data handling and hosting · dimensions (storage) · stability (version pinning)

## Consequence
Changing the model later means a **full re-index** → [[Flow - Document Lifecycle#Re-index]]

## Decision
❓ Pending
