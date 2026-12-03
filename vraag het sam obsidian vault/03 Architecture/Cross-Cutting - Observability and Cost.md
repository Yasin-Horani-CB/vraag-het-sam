---
type: layer
layer: X2
tags: [architecture, observability, cost]
status: planned
updated: 2026-12-03
---
# Cross-Cutting - Observability and Cost (X2)
Up: [[Target Architecture Overview#Layers]]

## Why ✅
The evaluation measures **search quality, response time, error behaviour, cost** (AP §4). The final evaluation must record **source versions and settings** (AP §3). Load tests and capacity analysis are needed for the growth scenarios.

## Per-request record 💡 (→ `ANSWER_LOG` in [[Layer - Storage]])
`request_id, timestamp, question, retrieved passage ids + scores, model id/version, prompt version, retrieval params, input/output tokens, cost estimate, latency per stage (embed / search / LLM / total), insufficient_info flag, error`

## Metrics 💡
p50/p95 latency per stage, tokens and € per question, insufficient-info rate, error rate, user feedback score

## Cost levers 💡
top_k / context size, model tier, prompt caching for the static system prompt, the short-circuit on "no context" → [[Layer - Answer Generation#Reliability 💡]]
