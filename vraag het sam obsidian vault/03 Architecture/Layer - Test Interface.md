---
type: layer
layer: L9
tags: [architecture, layer, frontend]
status: planned
updated: 2026-12-03
---
# Layer - Test Interface (L9)
Up: [[Target Architecture Overview#Layers]]

## Responsibility ✅
A **minimal or existing** interface so pilot users can ask questions and **check the sources** (AP §1, §3). Extensive frontend work and intranet Sam integration are **out of scope** → [[Scope]]

## Minimum features 💡
- Question input, answer display, a clickable citation list (title, version, section, snippet)
- A visible "insufficient information" state
- 💡 A thumbs up/down and free-text feedback per answer → pilot data → [[Evaluation Strategy#Pilot]]
- A disclaimer that the answers are AI-generated and should be checked against the source

## Constraint
It talks **only** through [[Layer - Backend API]]. No business logic in the UI.
