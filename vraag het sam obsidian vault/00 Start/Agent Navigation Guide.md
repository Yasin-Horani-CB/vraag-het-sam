---
type: guide
tags: [meta, agents]
updated: 2026-12-03
---
# Agent Navigation Guide

How an AI agent should use this vault. Back to [[Home]].

## Conventions
- **One concept per note.** Notes are short and chunked by `##` headings. Link to a section with `[[Note#Heading]]`.
- **Frontmatter** on every note: `type` (moc, guide, project, domain, layer, flow, adr, evaluation, template, finding, education), `status` where relevant (`decided`, `accepted` (ADRs), `proposed`, `open`, `planned`), `tags`, and `related`.
- **Status markers in the text:** ✅ decided/fact in the source · 🟡 proposal, to be confirmed · ❓ open question · 💡 analyst inference (not in the source; check before you rely on it).
- **Source traceability:** facts cite the section of the graduation plan as `(AP §n)`. See [[Source Documents]].
- **Language:** notes are in English. Dutch source terms are kept in *italics* and mapped in [[Glossary]].

## Routing a question
| Question is about… | Go to |
|---|---|
| a layer/component ("how does retrieval work?") | [[Target Architecture Overview#Layers]] → the `Layer - …` note |
| end-to-end behaviour | [[Flow - Query]] or [[Flow - Document Lifecycle]] |
| "why X?" / a technology choice | [[Decision Log]] → the ADR |
| quality, testing, acceptance | [[Evaluation Strategy]] |
| dates, phases, deliverables | [[Phasing and Timeline]] |
| scope ("is X in the MVP?") | [[Scope]] |
| terms | [[Glossary]] |
| risks / weak spots | [[Risk Register]] |
| creating new artefacts or code | [[Templates Index]] |
| building a task: TDD loop, pull request, review, merge, next task | [[Implementation Plan]] |
| resuming work in a new session; where a task stands; what was decided in a task | [[Tasks Index]] → the task note → **Resume here** |
| running the stack, settings, Docker commands | [[Deployment and Docker Setup]] |

## Maintenance rules (future sessions)
1. When code exists, add a `Code Map` section to each `Layer - …` note (paths, entry classes) instead of making parallel notes.
2. When an ADR is decided, update its `status`, the [[Decision Log]] and the ❓ markers in the affected layer notes.
3. Put new unknowns in [[Open Questions and Gaps]], and remove them once they are answered.
4. Keep [[Home]] as the single entry point. Every new note must be linked from at least one MOC.
