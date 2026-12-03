---
type: moc
tags: [architecture, diagrams, moc]
status: planned
related: ["[[Target Architecture Overview]]", "[[Flow - Query]]", "[[Flow - Document Lifecycle]]", "[[Way of Working]]", "[[Phasing and Timeline]]"]
updated: 2026-12-03
---
# Project Diagrams

Up: [[Home]] · Architecture: [[Target Architecture Overview]]

Every diagram of the project in one place. They are Mermaid code, so they render in Obsidian and on GitHub and can be edited as text.
Markers: ✅ decided · 🟡 proposed · ❓ open (see [[Decision Log]]). Current state (2026-12-03): **Python + FastAPI** ✅, **PDF** sources ✅, **PostgreSQL + pgvector** 🟡, embedding model ❓.

## 1. System context
Who and what the backend talks to. Dashed lines are future extensions, outside the MVP ([[Scope]]).

```mermaid
flowchart LR
  EMP["Employee"]
  ADM["Admin (Mens en Werk)"]
  subgraph CB["Consumentenbond, internal"]
    UI["Test interface (MVP)"]
    BE["Vraag het Sam backend<br/>Python + FastAPI ✅"]
    DB[("PostgreSQL + pgvector 🟡")]
  end
  CL["Claude API ✅"]
  EM["Embedding model ❓"]
  SAM["Intranet Sam (later)"]
  SP["SharePoint (later)"]
  HS["Holaspirit via MCP (later)"]
  EMP -->|"asks HR question"| UI
  UI -->|"REST /api/v1"| BE
  ADM -->|"add / replace / delete PDF"| BE
  BE -->|"documents, passages, vectors"| DB
  BE -->|"question + passages"| CL
  BE -->|"text to vectors"| EM
  SAM -.-> BE
  SP -.-> BE
  HS -.-> BE
```

## 2. Components inside the backend
Modular monolith with one module per layer ([[ADR-002 Application Architecture]] is still open). Module layout: [[TPL Code Scaffold - Module Layout#Python variant (FastAPI)]].

```mermaid
flowchart TB
  subgraph APP["FastAPI application"]
    API["api<br/>routes, auth, validation, errors"]
    ING["ingestion<br/>docling PDF parser, chunker"]
    RET["retrieval<br/>vector + full-text search, threshold"]
    GEN["generation<br/>prompt builder, Anthropic SDK"]
    CIT["citations<br/>check source ids + active version"]
    OBS["observability<br/>answer log, latency, cost"]
  end
  PG[("PostgreSQL + pgvector")]
  EMB["Embedding model"]
  CLA["Claude"]
  API -->|"admin: upload"| ING
  ING -->|"passages"| EMB
  ING -->|"store version + passages"| PG
  API -->|"question"| RET
  RET -->|"embed question"| EMB
  RET -->|"search active passages"| PG
  RET -->|"top-k passages"| GEN
  GEN -->|"grounded prompt"| CLA
  GEN --> CIT
  CIT -->|"answer + citations"| API
  API --> OBS
  OBS --> PG
```
Layer details: [[Layer - Document Ingestion]] · [[Layer - Chunking and Indexing]] · [[Layer - Embedding]] · [[Layer - Storage]] · [[Layer - Retrieval]] · [[Layer - Answer Generation]] · [[Layer - Citations]] · [[Layer - Backend API]]

## 3. Asking a question (read path)
The full sequence diagram, with failure branches, is in [[Flow - Query#Steps]]. In short:

```mermaid
flowchart LR
  Q["Question"] --> V{"Valid input?"}
  V -- no --> E400["400: clear message"]
  V -- yes --> R["Retrieve active HR passages"]
  R --> T{"Score above threshold?"}
  T -- no --> INS["'Insufficient information'<br/>(Claude not called)"]
  T -- yes --> C["Claude answers from passages only"]
  C --> K{"Valid citations?"}
  K -- no --> INS
  K -- yes --> A["Answer + citations"]
```

## 4. Document version lifecycle (write path)
Only `active` versions can be searched or cited. Steps: [[Flow - Document Lifecycle]].

```mermaid
stateDiagram-v2
  [*] --> processing: upload or replace
  processing --> active: all passages indexed
  processing --> failed: parse or index error
  active --> superseded: newer version becomes active
  active --> deleted: admin deletes
  superseded --> deleted: cleanup
  failed --> [*]
  deleted --> [*]
```

## 5. Data model
The ER diagram is in [[Layer - Storage#Logical data model 💡]]: SOURCE_DOCUMENT → DOCUMENT_VERSION → PASSAGE → EMBEDDING, plus ANSWER_LOG.

## 6. Kanban workflow per sprint
The board columns in Linear (team YAS). Rules: [[Way of Working#Scrum + Kanban ✅]].

```mermaid
stateDiagram-v2
  direction LR
  state "In Progress" as IP
  state "In Review" as IR
  [*] --> Backlog
  Backlog --> Todo: sprint planning
  Todo --> IP: start work
  IP --> IR: pull request opened
  IR --> IP: review or test not OK
  IR --> Done: merged into main
  Done --> [*]
```

## 7. Timeline 2027
Details: [[Phasing and Timeline]].

```mermaid
gantt
  title Vraag het Sam, graduation timeline 2027
  dateFormat YYYY-MM-DD
  axisFormat %d %b
  section Phases
  1 Start and analysis     :p1, 2027-02-08, 2027-02-19
  2 Research and design    :p2, 2027-02-22, 2027-04-09
  3 Backend MVP            :p3, 2027-04-12, 2027-05-14
  4 Pilot                  :p4, 2027-05-17, 2027-05-28
  5 Evaluation and dossier :p5, 2027-05-31, 2027-06-11
  6 Handover and defence   :p6, 2027-06-14, 2027-07-09
  section Milestones
  School milestone 1        :milestone, m1, 2027-03-22, 0d
  Direction fixed (ADRs)    :milestone, m2, 2027-04-09, 0d
  School milestone 2        :milestone, m3, 2027-05-10, 0d
  Dossier hand-in           :milestone, m4, 2027-06-14, 0d
```

## 8. Docker setup
Local and test environment with Docker Compose ([[ADR-005 Containerisation with Docker]]). Details: [[Deployment and Docker Setup]].

```mermaid
flowchart LR
  DEV["Developer / admin"] -->|"http://localhost:8000"| API
  subgraph COMPOSE["docker compose"]
    API["api<br/>Python + FastAPI<br/>port 8000"]
    DB[("db<br/>pgvector/pgvector 🟡<br/>port 5432")]
    CH[("chroma (alternative, E3)")]
    V1[["volume: uploads"]]
    V2[["volume: pgdata"]]
  end
  ENV[".env (not in git)"] -.->|"keys + settings"| API
  API --> DB
  API -.-> CH
  API --- V1
  DB --- V2
  API -->|"HTTPS"| CLA["Claude API"]
  API -->|"HTTPS"| EMB["Embedding model ❓"]
```

## Maintenance
When a decision changes (e.g. ADR-003 storage), update the labels with ✅/🟡/❓ in diagrams 1 and 2.
