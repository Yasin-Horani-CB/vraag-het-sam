---
type: adr
id: ADR-001
status: accepted
date: 2026-12-03
tags: [decisions, adr, language]
updated: 2026-12-03
---
# ADR-001 Programming Language (Java vs Python)

> ✅ **Decision (2026-12-03, project owner): Python with FastAPI.**
> ❓ The reasons and comparison evidence still need to be written down, because the graduation plan requires a justified comparison that is not based only on familiarity. See [[#Decision]].
Up: [[Decision Log]] · Research sub-question 2

## Context ✅ (AP §4 "Programmeertaal")
The student is an experienced **Java** backend developer. The existing systems (💡 likely Java) and the **knowledge of the team that will maintain it** count. Python has the broader RAG/AI ecosystem 💡. The preference **must not be based only on familiarity**.

## Criteria ✅
Fit with existing systems · support for the needed RAG functions · testability · error handling · development effort · maintenance · learning time · knowledge of the maintenance team

## Method ✅
Build **one small, equivalent backend task** in both languages → score in [[TPL Comparison Matrix]] → log via [[TPL Experiment Log]]
💡 Suggested task: "ingest 1 HR PDF, embed, retrieve top-k, call Claude, return the answer with citations". It touches every risky integration.

## Options 💡
| | Java | Python |
|---|---|---|
| Frameworks | Spring Boot (+ Spring AI) / LangChain4j | FastAPI (+ LlamaIndex / LangChain or plain SDK) |
| Anthropic SDK | Official Java SDK | Official Python SDK |
| Doc parsing | Apache Tika / PDFBox | pypdf, unstructured, docling |
| Fit with the org | High (existing skills) | ❓ depends on the team |

## Decision
✅ **Python + FastAPI** for the backend (decided 2026-12-03 by the project owner).

- Stack direction: FastAPI, the official Anthropic Python SDK, pydantic models, pytest → [[TPL Code Scaffold - Module Layout#Python variant (FastAPI)]]
- Source documents are **PDF** → [[Layer - Document Ingestion]]
- ❓ Rationale: still to be recorded by the project owner (which criteria tipped the balance)
- ❓ Evidence: the plan asks for a comparison on an equivalent small task (E1, Linear YAS-12). Either run it as confirmation, or record why the desk comparison was enough

## Consequences
- ➕ The broadest RAG and evaluation ecosystem (PDF parsing, embeddings, rerankers, evaluation tools)
- ➕ Fast prototyping during the research phase
- ➖ Learning a new language and ecosystem for a Java developer: plan learning time ([[Graduation Context]])
- ➖ Maintenance fit: check whether the future maintenance team can support Python ([[Open Questions and Gaps]] Q4)
