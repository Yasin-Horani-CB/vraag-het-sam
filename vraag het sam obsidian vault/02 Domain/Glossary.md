---
type: domain
tags: [domain, glossary]
updated: 2026-12-03
---
# Glossary
Up: [[Home]]

| Term | Dutch (source) | Meaning | See |
|---|---|---|---|
| RAG | retrieval-augmented generation | Find relevant passages and give them as context to an LLM that writes the answer (Lewis et al., 2020) | [[Target Architecture Overview]] |
| Embedding | embedding | Numeric vector that represents text so that passages can be searched **by meaning** | [[Layer - Embedding]] |
| Passage / chunk | passage | A fragment of a source document; the unit of retrieval and citation | [[Layer - Chunking and Indexing]] |
| Vector store | vectoropslag | Storage that supports similarity search over embeddings | [[Layer - Storage]] |
| Citation | bronverwijzing | Reference from the answer to the source passage, so the answer can be checked | [[Layer - Citations]] |
| Baseline | nulmeting | Measurement of the current situation (search time, pain points) before the MVP | [[Evaluation Strategy]] |
| MVP | — | Minimum viable product | [[Scope]] |
| ADR | Architecture Decision Record | Records context, alternatives, decision, status and consequences (Nygard) | [[Decision Log]] |
| MoSCoW | — | Must / Should / Could / Won't prioritisation | [[TPL Requirement]] |
| Prompt injection | promptinjectie | Input that tries to override the model's instructions (OWASP LLM01:2025) | [[Cross-Cutting - Security and Guardrails]] |
| MCP | Model Context Protocol | Protocol to connect LLMs to live tools/data; out of scope for the MVP | [[Growth and Extensibility]] |
| Sam | intranet Sam | Consumentenbond intranet; intended entry point | [[Vraag het Sam]] |
| Mens & Werk | — | HR department; content owner | [[Mens en Werk]] |
| Holaspirit | — | External tool, candidate for a future MCP connection | [[Growth and Extensibility]] |
| Evaluation rubric | beoordelingsrubric | Pre-agreed scoring criteria for answer correctness/completeness | [[Evaluation Question Set]] |
| Comparison matrix | vergelijkingsmatrix | Table that scores options against weighted criteria | [[TPL Comparison Matrix]] |
| Opdrachtgever | — | Client / sponsor in the company | [[Stakeholders]] |
| Beroepstaak | — | HBO-ICT professional task (e.g. D-1) | [[Professional Tasks Mapping]] |
