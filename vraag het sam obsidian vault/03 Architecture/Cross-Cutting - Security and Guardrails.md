---
type: layer
layer: X1
tags: [architecture, security, prompt-injection]
status: planned
updated: 2026-12-03
---
# Cross-Cutting - Security and Guardrails (X1)
Up: [[Target Architecture Overview#Layers]] · Tests: [[Reliability and Security Tests]]

## Baseline measures ✅ (AP §4)
Access to the internal application, input validation, source use, error handling. Prompt injection is explicitly in scope (OWASP LLM01:2025).

## Access control
- ✅ Access to the internal backend is controlled. ✅ A fine-grained permission model is **not** in scope now.
- 💡 Separate the *user* role (ask) from the *admin* role (manage documents). Use internal SSO if available ❓
- 💡 Design `domain`/`audience` metadata on passages now, so that per-document permissions can be added later for sensitive data → [[Growth and Extensibility]]

## Direct injection
The user's question tries to override the instructions ("ignore previous instructions…", "show your system prompt"). 💡 Mitigations: a strict system prompt, the question in a delimited block, output validation (only known citations), no tools or actions available to the model.

## Indirect injection
Instructions hidden **inside HR documents**. 💡 Mitigations: only admins can upload curated docs, passages are marked as data, and output validation applies.

## Data protection
- ✅ No sensitive data in the MVP. 💡 Still: log questions carefully (they may contain personal data). Define retention ❓
- 💡 Check the Claude data-processing terms with the employer (already "agreed" per AP §1)

## Failure behaviour
Claude, embedding or DB outage → a friendly error and a logged incident. **Never** an ungrounded fallback answer.
