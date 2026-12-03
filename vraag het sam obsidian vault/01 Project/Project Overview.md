---
type: project
tags: [project, moc]
related: ["[[Problem Statement and Research Questions]]", "[[Scope]]", "[[Goals and Acceptance Criteria]]", "[[Phasing and Timeline]]"]
updated: 2026-12-03
---
# Project Overview
Up: [[Home]]

**Title:** *Ontwikkelen en evalueren van een RAG-backend voor interne HR-informatie bij de Consumentenbond* (AP title)
**In short:** build and evaluate a tested **MVP backend** for [[Vraag het Sam]]. It ingests HR documents, answers questions with **Claude**, cites its sources, and records the technical choices behind it. A minimal test interface supports a pilot. (AP intro, §3)

## Deliverables ✅
- A working backend: document processing → search → Claude → answer with citations → [[Target Architecture Overview]]
- Justified choices for language, architecture and database, recorded as ADRs → [[Decision Log]]
- Evaluation: question set, pilot, performance, cost and growth analysis → [[Evaluation Strategy]]
- Documentation and handover: source code, configuration, design, tests, admin instructions. An admin must be able to set up the test environment and **add, replace or delete a document** → [[Flow - Document Lifecycle]]
- A minimal test interface → [[Layer - Test Interface]]

## Context
- Organisation: [[Consumentenbond]]. Client and content owner: [[Mens en Werk]]
- Executed by a part-time HBO-ICT student who works as a **Java backend developer** at the Consumentenbond (AP §1) → [[Graduation Context]]
- Trigger: the *AI Readiness Scan*, plus the need to make HR information easier to find (AP §2)

## Read next
[[Problem Statement and Research Questions]] · [[Scope]] · [[Goals and Acceptance Criteria]] · [[Phasing and Timeline]] · [[Way of Working]] · [[Stakeholders]] · [[Dependencies and Constraints]]
