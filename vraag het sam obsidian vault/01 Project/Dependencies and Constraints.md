---
type: project
tags: [project, constraints]
updated: 2026-12-03
---
# Dependencies and Constraints
Up: [[Project Overview]] · Source: AP §1, §4

## Fixed constraints ✅
- **Claude** is the generation model (agreed with the employer) → [[ADR-000 Claude as Generation Model]]
- Only **general, non-sensitive** HR information → [[Scope]]
- The choices must fit the **existing environment**, maintenance options and capacity. 💡 The existing environment is Java-based (the student is a Java backend developer)
- A minimal interface, so frontend work does not slow down evaluation

## Dependencies (confirmed at start) ✅
1. Available graduation hours (part-time)
2. **Current HR sources** from Mens & Werk
3. **Access to Claude** and to the test environment
4. **Cooperation of Mens & Werk** (sources and assessment)

→ Each one is an entry in [[Risk Register]].
