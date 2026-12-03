---
type: evaluation
tags: [evaluation, performance, growth]
updated: 2026-12-03
---
# Growth Scenarios and Load Tests
Up: [[Evaluation Strategy]] · Design: [[Growth and Extensibility]]

✅ Set up the scenarios **with the client**. For each one, set the volumes, load and acceptable performance **beforehand**. Use small-scale load tests and a capacity analysis. **Keep measured results separate from assumptions** about larger load (AP §4).

| Scenario | Variables to define ❓ | Measure | Extrapolate (label it as an assumption) |
|---|---|---|---|
| G1 More documents | e.g. ×10 docs/passages | indexing time, retrieval latency, storage | storage cost, index rebuild time |
| G2 More concurrent questions | e.g. N users/min | p95 latency, error rate, Claude rate limits | cost per month |
| G3 Another knowledge domain | e.g. + strategy docs | retrieval quality with domain filters | management effort |
