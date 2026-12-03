---
type: moc
tags: [tasks, moc, handover]
updated: 2026-12-03
---
# Tasks Index
Up: [[Home]] · Process: [[Implementation Plan]] · Template: [[TPL Task Note]]

Each Linear code task has one note here. Its file name is `YAS-nn <task title>`. The note holds:
- the evidence for each acceptance criterion
- the decisions taken during the task
- the reviews
- a **Resume here** block that says where the task stands

Linear stays the source of truth for the acceptance criteria and the status.

## Starting a new session
1. Read the **active task** below and open its note.
2. Read **Resume here**. It names the step, the next action, the branch and the last commit.
3. Check that it is still true: run `git log --oneline -3` on the branch named there, and look at the task in Linear.
4. Continue the loop from [[Implementation Plan#The loop for each task]].

> **Active task:** [[YAS-70 CI package vulnerability audit and protected main]]: In Review (PR #1). The re-review is done; the merge waits for Yasin.
> **Next tasks:**
> 1. YAS-71: one check script and cached runs
> 2. YAS-72: one place per fact in the vault
> 3. YAS-38: the embedding service (bge-m3)
>
> Each note is created when its task starts.

## All task notes
| Linear | Task note | Status |
|---|---|---|
| YAS-37 | [[YAS-37 Project setup FastAPI skeleton with Docker Compose and pgvector]] | ✅ Done (2026-12-03) |
| YAS-70 | [[YAS-70 CI package vulnerability audit and protected main]] | 🔍 In Review |

The order of the tasks that are still open is in [[Implementation Plan#Task order]].

## Keeping the notes useful
- Create the note when the task starts. Update **Resume here** after every loop step, not only at the end.
- Write facts with evidence: test names, commit ids, CI run ids. No chat summaries.
- When the task is done, update the active task above and the status in the table.
