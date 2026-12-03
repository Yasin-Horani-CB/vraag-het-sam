---
type: moc
tags: [architecture, moc]
status: planned
updated: 2026-12-03
---
# Target Architecture Overview
Up: [[Home]]

> ⚠️ **Planned architecture, not built yet.** The plan names the backend responsibilities (AP §4 "Architectuur"): **document input, indexing, search, calling Claude and offering backend interfaces**. The layering below makes those responsibilities explicit (💡 analyst decomposition). Whether they become modules of one application or separate services is open → [[ADR-002 Application Architecture]].

## Layers
| # | Layer | Responsibility (one line) | Depends on | Note |
|---|---|---|---|---|
| L1 | Document Ingestion | Accept, validate and parse HR documents into normalised text plus metadata and version | Storage | [[Layer - Document Ingestion]] |
| L2 | Chunking & Indexing | Split text into citable passages and trigger embedding and indexing | Embedding, Storage | [[Layer - Chunking and Indexing]] |
| L3 | Embedding | Turn passages and questions into vectors (provider is open) | external embedding model | [[Layer - Embedding]] |
| L4 | Storage | Keep documents, versions, passages, metadata and vectors consistent | — | [[Layer - Storage]] |
| L5 | Retrieval | Find the best current passages for a question | Embedding, Storage | [[Layer - Retrieval]] |
| L6 | Answer Generation | Build the prompt, call **Claude**, enforce grounding and "insufficient info" | Retrieval, Claude API | [[Layer - Answer Generation]] |
| L7 | Citations | Map answer statements to source passages; validate that they are current | Storage | [[Layer - Citations]] |
| L8 | Backend API | Expose the ask and admin endpoints; access control; validation; errors | L1, L6, L7 | [[Layer - Backend API]] |
| L9 | Test Interface | Minimal UI for the pilot; not a full frontend | L8 | [[Layer - Test Interface]] |
| X1 | Security & Guardrails | Access control, input validation, prompt-injection defence | all | [[Cross-Cutting - Security and Guardrails]] |
| X2 | Observability & Cost | Logs, latency, token cost, experiment settings | all | [[Cross-Cutting - Observability and Cost]] |

## How the layers connect
```mermaid
flowchart LR
  subgraph Admin path
    A[Admin] -->|upload/replace/delete| API
    API --> ING[L1 Ingestion] --> CH[L2 Chunking & Indexing] --> EMB[L3 Embedding]
    CH --> ST[(L4 Storage: docs, versions, passages, metadata, vectors)]
    EMB --> ST
  end
  subgraph Question path
    U[Employee] --> UI[L9 Test Interface] --> API[L8 Backend API]
    API --> RET[L5 Retrieval]
    RET --> EMB
    RET --> ST
    RET --> GEN[L6 Answer Generation]
    GEN -->|Messages API| CL[[Claude]]
    GEN --> CIT[L7 Citations] --> ST
    CIT --> API
  end
```
There are two independent pipelines that share Storage:
- **Write path** (offline, admin) → [[Flow - Document Lifecycle]]
- **Read path** (online, per question) → [[Flow - Query]]

## Design principles (derived) 💡
1. **Ports and adapters around every external dependency** (Claude, embedding provider, vector store, document parsers). This keeps the [[Experiment Protocol]] cheap: you swap one adapter and change one factor. It also leaves room for the open ADRs.
2. **Grounded or nothing:** generation only uses the retrieved passages. With no adequate passages, it gives the "insufficient information" response (AP §2–3).
3. **Version-aware everything:** only current versions are retrievable or citable (AP §3).
4. **Reproducibility:** every answer logs the model version, prompt version, retrieval settings and source versions (AP §3–4).
5. **Modular first, split later:** start as a modular application. A split into services must prove its value at the expected size (AP §4 states this trade-off) → [[ADR-002 Application Architecture]]

## Related
[[Project Diagrams]] · [[Deployment and Docker Setup]] · [[Growth and Extensibility]] · [[Decision Log]] · [[TPL Component Spec]] · [[TPL Code Scaffold - Module Layout]]
