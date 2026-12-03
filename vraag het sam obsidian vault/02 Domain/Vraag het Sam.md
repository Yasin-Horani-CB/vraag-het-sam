---
type: domain
tags: [domain, product]
updated: 2026-12-03
---
# Vraag het Sam
Up: [[Home]] · Source: AP §1

**"Vraag het Sam"** ("Ask Sam") is an internal project proposal for a **chatbot that gives employees information**. Its intended entry point is the intranet **Sam**.

## Broader ambition vs this project
| Broader ambition (project proposal) | This graduation project (MVP) |
|---|---|
| Chatbot for employee information across domains | **Backend for HR information only** |
| Entry through intranet Sam | Minimal or existing **test interface** ([[Layer - Test Interface]]) |
| Strategy docs, Consumentengids, SharePoint, MCP/Holaspirit | Out of scope → [[Scope#Out of scope (MVP) ✅]] |

## Core behaviour ✅
1. The employee asks an HR question in natural language.
2. The backend retrieves relevant passages from the selected HR documents → [[Layer - Retrieval]]
3. Claude writes an answer **grounded in those passages** → [[Layer - Answer Generation]]
4. The answer contains **source citations** → [[Layer - Citations]]
5. If the sources do not contain the answer, the backend reports **insufficient information** instead of guessing.

End-to-end: [[Flow - Query]]
