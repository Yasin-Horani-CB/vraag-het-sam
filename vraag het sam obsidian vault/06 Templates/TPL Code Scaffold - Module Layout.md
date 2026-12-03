---
type: template
tags: [templates, code, scaffold]
status: proposed
---
# TPL Code Scaffold - Module Layout
Up: [[Templates Index]] · Architecture: [[Target Architecture Overview]]
💡 A language-neutral scaffold that follows the layers and **ports and adapters**. Use whichever variant [[ADR-001 Programming Language]] chooses. Module boundaries = [[ADR-002 Application Architecture]] option 1 (splittable into option 2).

## Modules (both variants)
| Module | Layer | Contains |
|---|---|---|
| `api` | L8 | controllers, DTOs, auth, error mapping |
| `ingestion` | L1, L2 | parsers, chunker, indexing service |
| `retrieval` | L5 | retriever, ranking, threshold |
| `generation` | L6, L7 | prompt builder, Claude client, citation validator |
| `domain` | — | entities: SourceDocument, DocumentVersion, Passage, Answer, Citation |
| `ports` | — | interfaces below |
| `adapters` | L3, L4 | embedding providers, vector store(s), repositories |
| `observability` | X2 | answer log, metrics |

## Port interfaces
```
DocumentParser      parse(file, mediaType) -> ParsedDocument
Chunker             chunk(ParsedDocument) -> List<PassageDraft>
EmbeddingModel      embedDocuments(List<String>) -> List<Vector>; embedQuery(String) -> Vector; modelId()
PassageStore        upsert(version, passages); activate(versionId); delete(documentId); search(vector, filters, k) -> List<ScoredPassage>
DocumentRepository  save/get/list/updateStatus
AnswerGenerator     generate(question, List<ScoredPassage>) -> DraftAnswer
CitationValidator   validate(DraftAnswer, suppliedPassages) -> Answer
AnswerLog           record(AnswerTrace)
```

## Java variant (Spring Boot)
```
src/main/java/nl/consumentenbond/vraaghetsam/
  api/            QuestionController, DocumentAdminController, ProblemDetailsHandler
  ingestion/      IngestionService, parser/TikaDocumentParser, HeadingChunker
  retrieval/      RetrievalService
  generation/     AnswerService, PromptBuilder, ClaudeAnswerGenerator, CitationValidator
  domain/         SourceDocument, DocumentVersion, Passage, Answer, Citation
  ports/          (interfaces above)
  adapters/       embedding/…, store/PgVectorPassageStore, …
  observability/  AnswerLogRepository
src/test/java/…   unit per module + Testcontainers integration
```

## Python variant (FastAPI)
```
vraaghetsam/
  api/            routes_questions.py, routes_documents.py, errors.py, auth.py
  ingestion/      service.py, parsers/, chunker.py
  retrieval/      service.py
  generation/     service.py, prompt_builder.py, claude_generator.py, citations.py
  domain/         models.py (pydantic)
  ports/          protocols.py (typing.Protocol)
  adapters/       embedding/, store/
  observability/  answer_log.py
tests/            unit/, integration/ (testcontainers), eval/ (question-set runner)
Dockerfile, docker-compose.yml, .env.example, .dockerignore   → [[TPL Docker Setup]]
```

## Config keys (both)
`claude.model`, `claude.max_tokens`, `claude.timeout`, `embedding.provider`, `embedding.model`, `retrieval.top_k`, `retrieval.score_threshold`, `retrieval.max_context_tokens`, `prompt.version`, `insufficient_info.text`
