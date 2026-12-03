---
type: domain
tags: [domain, data, sources]
updated: 2026-12-03
---
# HR Knowledge Sources
Up: [[Home]] · Related: [[Layer - Document Ingestion]] · [[Layer - Storage]]

## What is in scope ✅
- **Selected general HR information** that currently contains **no sensitive data** (AP §1)
- Owner: [[Mens en Werk]]

## To be determined in phase 1 ❓ (AP §1)
- Number of documents
- Size
- **File formats** (💡 likely PDF, Word, intranet pages, SharePoint exports)
- **Versions** (how current versions are identified)
- **Ownership** per document
- User needs (which questions employees actually ask)
→ record each document with [[TPL Source Document Record]]

## Explicitly excluded ✅
Personnel files, salary data, strategy documents (for now), the Consumentengids archive → [[Scope]]

## Requirements derived for the system 💡
- Every chunk must keep: `document_id`, `title`, `version`, `owner`, `source_location`, `section/page` → needed for [[Layer - Citations]]
- Only **current** versions may be cited (AP §3) → old versions must be deactivated on replacement → [[Flow - Document Lifecycle]]
- Deletion must remove the chunks **and** the vectors → [[ADR-003 Storage and Vector Search]]
