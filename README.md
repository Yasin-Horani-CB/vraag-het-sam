# Vraag het Sam

Knowledge base and project context for **Vraag het Sam**: an internal chatbot concept for Consumentenbond employees. Version one is a **RAG backend for general HR information**. Answers are generated with **Claude** and always cite their HR source.

> **Status (December 2026):** design and preparation phase. **No application code exists yet.** The design documented here is the *planned* system. Development starts in February 2027.

## What the project delivers
- A tested **backend MVP** that ingests selected, non-sensitive HR documents, retrieves relevant passages, and answers employee questions through Claude with **source citations**. It reports clearly when the sources don't contain the answer.
- Justified choices for **programming language (Java vs Python)**, **architecture** (modular application vs services) and **storage/vector search**, recorded as Architecture Decision Records.
- An evaluation with a question set (≥ 50 questions), reliability and prompt-injection tests, and a pilot.
- A minimal test interface. Full integration into the intranet *Sam* is out of scope for the MVP.

## Repository layout
| Folder | Purpose |
|---|---|
| [`vraag het sam/`](vraag%20het%20sam/) | Future code project. Contains [`CLAUDE.md`](vraag%20het%20sam/CLAUDE.md): the key project rules and context for Claude Code sessions (in Dutch) |
| [`vraag het sam obsidian vault/`](vraag%20het%20sam%20obsidian%20vault/) | Obsidian knowledge vault, structured for both people and AI agents |

### Vault structure
| Folder | Contents |
|---|---|
| `00 Start` | **Entry point (`Home.md`)**, agent navigation guide, source documents |
| `01 Project` | Overview, problem statement, scope, acceptance criteria, timeline, way of working, stakeholders |
| `02 Domain` | Consumentenbond, Vraag het Sam, Mens & Werk (HR), HR sources, glossary (NL ↔ EN) |
| `03 Architecture` | Target architecture, one note per layer, query and document-lifecycle flows, growth |
| `04 Decisions` | Decision log and ADR-000 … ADR-004 |
| `05 Evaluation` | Evaluation strategy, question set and rubric, reliability/security tests, experiment protocol |
| `06 Templates` | Scaffolding templates: ADR, experiment log, comparison matrix, requirement, test case, API endpoint, prompt spec, code module layout (Java and Python), sprint, meetings |
| `07 Education` | HBO-ICT graduation context and mapping to professional tasks |
| `08 Findings` | First-run summary, risk register, recommended skills and agents, open questions |

## How to use it
- **People:** open `vraag het sam obsidian vault/` as a vault in [Obsidian](https://obsidian.md) and start at `00 Start/Home.md`.
- **AI agents / Claude Code:** start in `vraag het sam/`. `CLAUDE.md` is loaded automatically and points to the vault. In the vault, follow `[[wikilinks]]` from `Home.md`. Every note marks its content as ✅ decided, 🟡 proposed, ❓ open or 💡 inference.

## Key dates (2027)
Start 8 Feb · technical direction fixed 9 Apr · MVP build 12 Apr – 14 May · pilot 17–28 May · MVP and dossier 11 Jun.

## Issue tracking
Linear, team **YAS**: https://linear.app/vraag-het-sam/team/YAS/overview
