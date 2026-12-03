---
type: evaluation
tags: [evaluation, research, experiments]
updated: 2026-12-03
---
# Experiment Protocol
Up: [[Evaluation Strategy]] · Process: [[Way of Working#Research discipline ✅]]

## Rules ✅ (AP §4 "Experimenten en bewijs")
1. Use the same approved HR sources and development questions for all compared options
2. **Fix the criteria and weights before scoring**
3. Change **one relevant factor per experiment**. Record all other settings, **including the Claude version**
4. Measure: search quality, response time, error behaviour, cost, the effort to make a change
5. Put the results in the **comparison matrix**. Keep deviations, limitations and missing data visible
6. Keep the evaluation set separate from the development questions

## Experiment backlog 💡
| # | Factor | Options | Feeds |
|---|---|---|---|
| E1 | Language | Java vs Python (same small task) | [[ADR-001 Programming Language]] |
| E2 | Architecture | modular monolith vs 2 services | [[ADR-002 Application Architecture]] |
| E3 | Storage | pgvector vs dedicated vector DB | [[ADR-003 Storage and Vector Search]] |
| E4 | Embedding | 2–3 models | [[ADR-004 Embedding Model]] |
| E5 | Chunking | heading-based vs fixed size | [[Layer - Chunking and Indexing]] |
| E6 | Retrieval | vector vs hybrid; top_k; threshold | [[Layer - Retrieval]] |
| E7 | Citations | prompt markers vs native citations | [[Layer - Citations]] |

Templates: [[TPL Experiment Log]] · [[TPL Comparison Matrix]]
