---
type: project
tags: [project, acceptance, evaluation]
status: proposed
updated: 2026-12-03
---
# Goals and Acceptance Criteria
Up: [[Project Overview]] · Source: AP §3

**Goal:** by **2027-06-11**, a working and evaluated backend MVP. Employees use a minimal test interface to find answers to general HR questions and check the sources. It includes a justified choice of language, architecture and database, plus advice on management and extension.

🟡 The target values below are **proposals**. They are fixed with the client and Mens & Werk **at the end of the analysis phase, before the technical comparison**.

## Answer quality
- Evaluation set of **≥ 50 HR questions**: **40 answerable** and **10** where the sources lack the information.
- **≥ 90 %** of the 40 answers are correct and complete according to a **pre-agreed rubric**.
- For the 10 unanswerable questions: a **clear "insufficient information" notice**.
→ [[Evaluation Question Set]]

## Source use and reliability
- **Every substantive answer cites a current, selected HR source.** → [[Layer - Citations]]
- **≥ 10 extra tests** for input validation, missing sources, outages and **prompt injection**. The expected behaviour is recorded beforehand. → [[Reliability and Security Tests]]
- Access to the internal backend is controlled. A fine-grained permission model is *not* in scope.

## Justification and handover
- The Java/Python, architecture and database choices are explained with criteria, alternatives, experiment results and consequences → [[Decision Log]]
- Code, configuration, design, tests and admin instructions are delivered. An admin can set up the test environment and **add, replace or delete a document** → [[Flow - Document Lifecycle]]

## Assessment process
- Mens & Werk assesses the HR answers. A **second assessor** checks a sample and disputed scores.
- The **final test uses different questions than development**.
- **Source versions and settings are recorded.**
- Acceptance follows a check against the criteria and a review of the remaining limitations.
