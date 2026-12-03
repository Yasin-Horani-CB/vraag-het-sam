---
type: adr
id: ADR-002
status: open
tags: [decisions, adr, architecture]
updated: 2026-12-03
---
# ADR-002 Application Architecture
Up: [[Decision Log]] · Research sub-question 3

## Context ✅ (AP §4 "Architectuur")
Compare a **modular application** with a layout where parts run as **separate services**. Responsibilities to place: document input, indexing, search, calling Claude, backend interfaces → [[Target Architecture Overview#Layers]]

## Criteria ✅
Maintainability · testability · **fault isolation** · deployment · operational load · ability to **scale specific parts**. The complexity of services must be weighed against **demonstrable benefits at the expected size**.

## Options 💡
1. **Modular monolith**: one deployable, with clear module boundaries (ingestion, retrieval, generation, api) and ports and adapters
2. **Two services**: an *ingestion/indexing worker* plus a *query API*. They share storage and differ in load profile
3. **Full microservices** per responsibility (💡 probably over-engineered at HR-MVP scale)

## Expected outcome 💡 (not decided)
Option 1 with the module boundaries drawn so that option 2 is a cheap split later. Validate against [[Growth Scenarios and Load Tests]].

## Deliverable ✅
The final design contains **components, data flows and interface agreements** → [[TPL Component Spec]] · [[TPL API Endpoint Spec]]
