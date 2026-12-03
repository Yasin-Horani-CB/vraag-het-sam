---
type: project
tags: [project, research]
related: ["[[Decision Log]]", "[[Evaluation Strategy]]"]
updated: 2026-12-03
---
# Problem Statement and Research Questions
Up: [[Project Overview]]

## Trigger (AP §2)
Employees look for HR answers in many places, ask by e-mail or ask colleagues. Mens & Werk wants HR documents to be easier to access. The AI Readiness Scan started the broader learning project.

## Problem statement ✅
It is not yet well founded how a RAG backend with Claude can **reliably** give access to general HR information and **grow later**. Language, architecture and database are not chosen yet. These choices must fit the existing environment, the maintenance options and the available capacity. A **baseline measurement** (*nulmeting*) establishes the current search time and pain points.

## Desired change
Employees ask HR questions through a simple interface, get answers **with sources**, and get **a clear notice when information is missing**. The design must show what growth in documents and usage means. The pilot investigates time saved and answer quality.

## Main question
> How can the Consumentenbond design, build and evaluate a RAG backend with Claude that reliably gives access to general HR information and supports future growth, based on justified choices for programming language, architecture and database?

## Sub-questions → where they are answered
| # | Sub-question | Answered in |
|---|---|---|
| 1 | Which HR information needs, document characteristics and quality requirements set the MVP scope and acceptance criteria? | [[HR Knowledge Sources]], [[Goals and Acceptance Criteria]] (phase 1) |
| 2 | How well do Java and Python fit (integration, knowledge, development, testability, maintenance)? | [[ADR-001 Programming Language]] |
| 3 | Which architecture fits the responsibilities, current size and expected growth? | [[ADR-002 Application Architecture]] |
| 4 | Which database/search solution supports documents, passages, metadata and vectors, including updates, deletion, cost and management? | [[ADR-003 Storage and Vector Search]], [[ADR-004 Embedding Model]] |
| 5 | How well does the MVP meet the requirements for quality, source use, search time, performance and cost? | [[Evaluation Strategy]] |
| 6 | Which next steps are needed for management, scaling and other knowledge domains? | [[Growth and Extensibility]] |
