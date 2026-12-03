---
type: layer
layer: L2
tags: [architecture, layer, indexing]
status: planned
updated: 2026-12-03
---
# Layer - Chunking and Indexing (L2)
Up: [[Target Architecture Overview#Layers]] · Flow: [[Flow - Document Lifecycle]]

## Responsibility
Split the parsed sections into **passages** that are small enough to retrieve precisely and large enough to be self-contained. Then get them **embedded** ([[Layer - Embedding]]) and **indexed** ([[Layer - Storage]]).

## Inputs → outputs
- In: `SourceDocument.sections[]`
- Out: `Passage{id, document_id, document_version, heading_path, page, ordinal, text, token_count, embedding}`

## Design levers (experiment candidates) 💡
| Lever | Options | Why it matters |
|---|---|---|
| Chunk boundary | fixed tokens / per heading / sentence windows | Citation precision vs context |
| Chunk size and overlap | e.g. 200–800 tokens, 0–20 % overlap | Recall vs noise |
| Context prefix | prepend title and heading path to the chunk text | HR docs often say "it" without a subject |
| Re-index trigger | per document version | Updates and deletion (AP §4 DB criteria) |
→ Record each change via [[TPL Experiment Log]] (one factor at a time — [[Experiment Protocol]])

## Rules
- 💡 The passage keeps everything [[Layer - Citations]] needs (doc id, version, heading, page).
- ✅ Indexing time is a storage selection criterion (AP §4) → measure it.
- 💡 A document version becomes `active` only after **all** its passages are indexed (atomic switch) → [[Flow - Document Lifecycle#Replace]]
