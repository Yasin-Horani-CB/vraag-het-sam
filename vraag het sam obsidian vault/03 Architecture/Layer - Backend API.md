---
type: layer
layer: L8
tags: [architecture, layer, api]
status: planned
updated: 2026-12-03
---
# Layer - Backend API (L8)
Up: [[Target Architecture Overview#Layers]]

## Responsibility
The **backend interfaces** (AP §1). They expose the question and admin capabilities to the test UI and, later, to intranet Sam. They also enforce **access control, input validation and error handling** (AP §4).

## Question endpoint 💡
`POST /api/v1/questions` → `{question}` → `{answer, citations[], insufficient_info, request_id}`
Details: [[TPL API Endpoint Spec]] · Flow: [[Flow - Query]]

## Admin endpoints
✅ Required capability: add, replace, delete a document (AP §3). 💡 Shape:
- `POST /api/v1/documents` (upload + metadata)
- `PUT /api/v1/documents/{id}` (new version)
- `DELETE /api/v1/documents/{id}`
- `GET /api/v1/documents` (list with version and status)
Flow: [[Flow - Document Lifecycle]]

## Cross-cutting duties
- Authentication (internal only) and admin role separation → [[Cross-Cutting - Security and Guardrails#Access control]]
- Validation: length limits, empty input, language, rate limits
- Uniform error model (💡 RFC 7807 problem+json). No stack traces or prompt contents in responses
- `request_id` correlation → [[Cross-Cutting - Observability and Cost]]

## Contract stability 💡
Version the API (`/v1`) from the start, because intranet Sam integration comes later → [[Growth and Extensibility]]
