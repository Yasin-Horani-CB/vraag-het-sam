---
type: layer
layer: L7
tags: [architecture, layer, citations]
status: planned
updated: 2026-12-03
---
# Layer - Citations (L7)
Up: [[Target Architecture Overview#Layers]]

## Responsibility
Make every substantive answer **checkable**. Attach references to **current, selected HR sources** (AP §1, §3) that the user can open in the [[Layer - Test Interface]].

## Rules
- ✅ **Every substantive answer** cites ≥ 1 current source (acceptance criterion → [[Goals and Acceptance Criteria#Source use and reliability]])
- 💡 Only cite passage ids that were **actually supplied** in the prompt. Reject or strip invented ids
- 💡 Re-check at response time that the cited version is still `active`
- 💡 An answer without valid citations is downgraded to "insufficient information" or flagged

## Output shape 💡
`Citation{source_id, document_title, version, heading_path, page, snippet, link}` → see [[TPL API Endpoint Spec]]

## Option 💡
Claude's native citations feature on document content blocks, compared with prompt-based `[S1]` markers. This is an experiment candidate.
