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
❓ Pending (2027-04-09, after experiment E4, YAS-50)

## Provisional use in the prototype 🟡
On 2026-12-03 Yasin chose **bge-m3** as the provisional model for the prototype tasks YAS-38 and YAS-39. The reasons:
- It is open source and free.
- It runs locally in a Docker container, so the HR PDFs stay on the machine and no external service is needed.
- It is multilingual and handles Dutch well.

This is a working assumption, **not** the decision. E4 still compares it with Voyage AI. The model sits behind the `EmbeddingModel` port, so a change costs a re-index but no code changes in the core.
