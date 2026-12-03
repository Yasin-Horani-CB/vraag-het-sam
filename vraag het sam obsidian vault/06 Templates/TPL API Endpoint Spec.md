---
type: api
endpoint: "{{METHOD}} /api/v1/{{path}}"
auth: {{user | admin}}
tags: [api]
---
# {{METHOD}} /api/v1/{{path}}
Up: [[Layer - Backend API]]
## Purpose
## Request
```json
{ "question": "Hoeveel vakantiedagen heb ik?" }
```
## Response 200
```json
{
  "request_id": "uuid",
  "answer": "…",
  "insufficient_info": false,
  "citations": [
    {"source_id": "S1", "document_title": "…", "version": "2026-09",
     "heading_path": "Verlof > Vakantiedagen", "page": 3, "snippet": "…", "link": "…"}
  ]
}
```
## Errors (application/problem+json)
| Status | When |
|---|---|
| 400 | validation failed |
| 401/403 | auth/role |
| 503 | dependency (Claude/DB/embedding) unavailable |
## Validation rules
## Linked tests
