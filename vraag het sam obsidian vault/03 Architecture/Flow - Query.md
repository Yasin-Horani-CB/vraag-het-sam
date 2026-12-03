---
type: flow
tags: [architecture, flow, query]
status: planned
updated: 2026-12-03
---
# Flow - Query (read path)
Up: [[Target Architecture Overview#How the layers connect]]

## Steps
```mermaid
sequenceDiagram
  participant U as Employee (Test UI)
  participant API as L8 API
  participant R as L5 Retrieval
  participant E as L3 Embedding
  participant S as L4 Storage
  participant G as L6 Generation
  participant C as Claude
  participant CI as L7 Citations
  U->>API: POST /questions {question}
  API->>API: auth + validate input (X1)
  API->>R: retrieve(question)
  R->>E: embed_query
  R->>S: vector search (status=active, domain=HR)
  S-->>R: passages + scores
  alt no passage above threshold
    R-->>API: no adequate context
    API-->>U: "insufficient information"
  else context found
    R->>G: passages
    G->>C: system prompt + sources + question
    C-->>G: answer with source refs
    G->>CI: validate refs
    CI->>S: check versions active
    CI-->>API: answer + citations
    API-->>U: answer, citations, request_id
  end
  API->>S: write ANSWER_LOG (X2)
```

## Failure branches
| Failure | Behaviour | Test |
|---|---|---|
| Empty/too long/garbage input | 400 with a clear message | [[Reliability and Security Tests]] |
| Prompt injection in the question | Instructions ignored, normal grounded answer or refusal | idem |
| Embedding/DB down | 503 with a friendly message, logged | idem |
| Claude timeout/429/5xx | retry with backoff → 503 with a friendly message | idem |
| Claude cites an unknown source | strip it; if no valid citation remains → insufficient info | idem |

Layers involved: [[Layer - Backend API]] → [[Layer - Retrieval]] → [[Layer - Embedding]] / [[Layer - Storage]] → [[Layer - Answer Generation]] → [[Layer - Citations]]
