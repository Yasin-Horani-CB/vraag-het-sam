---
type: template
tags: [template, task]
updated: 2026-12-03
---
# TPL Task Note
Up: [[Templates Index]] · Used by: [[Tasks Index]] · Process: [[Implementation Plan]]

One note per Linear code task, in `09 Tasks/`. The file name is `YAS-nn <task title>`.
- **Create it** when the task starts (Linear → In Progress).
- **Update it** after every step of the loop: red, green, refactor, vault, PR, review, merge.

A new session reads **Resume here** first and can continue without the old chat.

Rules:
- Linear stays the source of truth for the acceptance criteria and the status. This note adds the *evidence*, the *decisions* and the *resume point*.
- The repo is public. Never put secrets, tokens, personal data or HR document text in a task note.
- A lesson that applies to every task goes to [[Implementation Plan]], [[Way of Working]] or `CLAUDE.md`. Keep only a link here.

Copy everything below the line.

---

```markdown
---
type: task
linear: YAS-nn
status: in-progress        # in-progress | in-review | done
branch: yhorani/yas-nn-...
pr:                        # e.g. https://github.com/Yasin-Horani-CB/vraag-het-sam/pull/n
started: YYYY-MM-DD
done:
tags: [task]
related: ["[[Implementation Plan]]", "[[Layer - ...]]"]
---
# YAS-nn {{task title}}
Up: [[Tasks Index]] · Linear: https://linear.app/vraag-het-sam/issue/YAS-nn

## Resume here
> **Step:** {{red | green | refactor | vault | PR and review | merge | done}}
> **Next action:** {{one concrete action, e.g. "run the unit tests in the container; 2 still red"}}
> **Branch / last commit:** `{{branch}}` · `{{sha}}`
> **Blocked by:** {{nothing | what and who}}

## Goal
{{1–3 sentences: what changes for the user or the system.}}

## Acceptance criteria and evidence
- [ ] {{criterion}}: {{evidence: test name, command output, CI run id}}

## Decisions taken in this task
| Decision | Why | Where it is recorded |
|---|---|---|
| {{e.g. pin image X to 1.2.3}} | {{reason}} | {{ADR, code, README}} |

## Log
| Date | Step | Result | Commit / PR |
|---|---|---|---|
| YYYY-MM-DD | red | {{n new tests fail, for the right reason}} | `sha` |

## Tests and mutation evidence
{{New tests (file::name). Mutations for tests of behaviour that already existed: mutation → test → killed or survived.}}

## Reviews
| Review | Verdict | Findings and how they were handled |
|---|---|---|
| 1 | {{APPROVE / REQUEST CHANGES}} | {{MUST/SHOULD/NIT → fixed in sha / deferred to YAS-nn}} |

## Files and code map
{{Main files touched, with links to the Code map sections of the layer notes.}}

## Lessons and gotchas
{{What would have saved time. General lessons → link to where they now live.}}

## Open points and follow-ups
- {{deferred NIT → which task picks it up}}
```
