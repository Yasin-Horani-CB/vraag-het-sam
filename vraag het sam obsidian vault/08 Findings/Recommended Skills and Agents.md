---
type: finding
tags: [findings, skills, agents, claude-code]
updated: 2026-12-03
---
# Recommended Skills and Agents
Up: [[First Run Summary]]

## Skills
*Claude Code skills that already exist or are worth creating, for future sessions on this project.*
| Skill | Exists? | Why for this project |
|---|---|---|
| `claude-api` | ✅ built-in | Anthropic SDK usage, model ids, prompt caching, citations, token counting. Core of [[Layer - Answer Generation]] |
| `code-review` / `security-review` | ✅ built-in | Review the RAG chain and the guardrails (R-01..R-03) |
| `simplify` | ✅ built-in | Keep the modular monolith lean (R-12) |
| `dataviz` | ✅ built-in | Charts for the comparison matrices, latency/cost, eval results (dossier) |
| `init` | ✅ built-in | Create a CLAUDE.md once the repo exists that points to this vault |
| **`adr`** (create) | 🆕 custom | Scaffold an ADR from [[TPL ADR]] and update the [[Decision Log]] |
| **`experiment`** (create) | 🆕 custom | Create [[TPL Experiment Log]] entries and enforce the one-factor and record-settings rules |
| **`eval-run`** (create) | 🆕 custom | Run the question set against the API, store results with settings and source versions, compute the scores → [[Evaluation Strategy]] |
| **`vault-sync`** (create) | 🆕 custom | After code changes, update the `Code map` sections in the layer notes and the ADR statuses ([[Agent Navigation Guide#Maintenance rules (future sessions)]]) |

## Agents
| Agent | Role | Inputs | Output |
|---|---|---|---|
| **rag-architect** | Guards the layer boundaries and ports; reviews designs against [[Target Architecture Overview]] and the ADRs | design or PR | deviations, suggestions |
| **eval-judge** | First-pass scoring of answers with the rubric (humans stay the final judges: M&W + 2nd assessor) | answers + gold | provisional scores + disagreements |
| **red-team / prompt-injection tester** | Generates and runs injection and abuse cases (RS-09..11 and beyond) | API endpoint | failures with repro |
| **experiment-analyst** | Turns experiment logs into comparison matrices; flags confounded factors | E-logs | matrix + caveats |
| **vault-librarian** | Keeps this vault current and linked; answers "where is X documented?" | changes | updated notes |
| **dossier-writer** | Drafts report sections (Dutch, APA) from the vault, mapped to the professional tasks | vault | draft text |
💡 Keep agents few and narrow. eval-judge and red-team give the most value toward the acceptance criteria.
