---
type: layer
layer: L3
tags: [architecture, layer, embedding]
status: open
updated: 2026-12-03
---
# Layer - Embedding (L3)
Up: [[Target Architecture Overview#Layers]] · Decision: [[ADR-004 Embedding Model]]

## Responsibility
Convert passages (at index time) and questions (at query time) into vectors with the **same model and settings**.

## Key facts
- ✅ Claude generates the answers. **Embeddings have a different role** in the search chain and the embedding model is **assessed separately** (AP §1, §4).
- 💡 Anthropic does not offer its own embedding model. The cited Anthropic embeddings doc points to third-party providers (e.g. Voyage AI). Local/open-source models are an alternative, and are relevant for data residency.

## Interface 💡
`EmbeddingModel` port: `embed_documents(texts) -> vectors`, `embed_query(text) -> vector`, `model_id`, `dimensions`.
Store `model_id` and `dimensions` with every vector. **Changing the model means re-indexing everything** → [[Flow - Document Lifecycle#Re-index]]

## Selection criteria
Dutch-language quality (HR docs are Dutch 💡), retrieval quality on the development questions, cost, latency, hosting and data handling, vector dimensions (storage cost) → [[TPL Comparison Matrix]]
