---
type: layer
tags: [architecture, growth, scalability]
status: planned
updated: 2026-12-03
---
# Growth and Extensibility
Up: [[Target Architecture Overview]] · Research sub-question 6 → [[Problem Statement and Research Questions]]

## Growth scenarios ✅ (AP §4 "Toekomstige groei")
1. **More documents**
2. **More concurrent questions**
3. **Another knowledge domain**
For each one, set the volumes, load and acceptable performance **beforehand**. Small load tests and a capacity analysis support the expected effect on response time, storage, cost and management. **Keep measured results separate from assumptions.** → [[Growth Scenarios and Load Tests]]

## Known future extensions (out of MVP scope)
| Extension | Impact on the design 💡 |
|---|---|
| Intranet **Sam** integration | Stable, versioned API; SSO |
| **SharePoint** auto-sync | A new ingestion source adapter; change detection → [[Layer - Document Ingestion]] |
| Strategy docs / Consumentengids archive | `domain` metadata, per-domain filters, larger index |
| **MCP** live data (e.g. Holaspirit) | A tool-use step in [[Layer - Answer Generation]]; a new trust boundary |
| Sensitive data (personnel, salary) | A fine-grained permission model and per-passage ACL filters in retrieval |

## Design hooks to build now (cheap) 💡
`domain` field · `audience`/ACL placeholder · ports and adapters · versioned API · per-request logging
