---
type: adr
id: ADR-001
status: open
tags: [decisions, adr, language]
updated: 2026-12-03
---
# ADR-001 Programming Language (Java vs Python)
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
❓ Pending (deadline 2027-04-09). Fill in using [[TPL ADR]].
