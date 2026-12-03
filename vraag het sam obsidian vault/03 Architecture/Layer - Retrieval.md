---
type: layer
layer: L5
tags: [architecture, layer, retrieval, search]
status: planned
updated: 2026-12-03
---
# Layer - Retrieval (L5)
Up: [[Target Architecture Overview#Layers]] · Flow: [[Flow - Query#Steps]]

## Responsibility
For a validated question, return the **top-k most relevant current passages** with scores. If nothing passes the threshold, signal **"no adequate context"**, which drives the insufficient-information answer.

## Steps 💡
1. Embed the question → [[Layer - Embedding]]
2. Vector similarity search, **filtered** on `status=active` and `domain=HR` → [[Layer - Storage]]
3. Optional: hybrid search (keyword + vector) and/or re-ranking. These are experiment candidates; HR text has many exact terms ("verlof", "WKR", "cao")
4. Apply the score threshold, deduplicate, order by score, and enforce the token budget
5. Return `RetrievedPassage[]{passage, score, doc metadata}`

## Parameters (log them per answer)
`top_k`, `score_threshold`, `hybrid_weight`, `reranker`, `max_context_tokens` → [[Cross-Cutting - Observability and Cost]]

## Quality measures
Retrieval hit rate / recall@k on the development questions with known source passages. This is separate from answer quality → [[Evaluation Strategy#Metrics]]
