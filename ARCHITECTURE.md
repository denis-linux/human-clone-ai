# Architecture / Архитектура
## Principle
Separate the person-specific experience from replaceable computational intelligence. A digital behavioral model is not a verified copy of consciousness.
## Pipeline
```mermaid
flowchart TD
 A[ChatGPT export] --> B[Immutable local archive]
 B --> C[Parse roles timestamps branches]
 C --> D[Evidence and experience extractor]
 D --> E[Chat summaries and candidate memories]
 E --> F[Owner review and conflict resolution]
 F --> G[Typed personal memory]
 Q[New request] --> H[Attention and retrieval]
 G --> H
 H --> I[MCP neuroprocessor]
 I --> J[Grounded response or abstention]
 J --> K[Proposed new experience]
 K --> E
```
## Functions
| Module | Input | Output |
|---|---|---|
| Import | ZIP/JSON | normalized messages, role, time, branch, ID |
| Extractor | conversation chunks | evidence-backed candidate memories |
| Summarizer | chat | concise summary, topics, source pointers |
| Review | candidates | accepted/rejected/corrected records |
| Storage | reviewed records | versioned episodic, semantic, procedural and identity memory |
| Attention | query | bounded relevant evidence, ranked by relevance, recency, confidence |
| Neuroprocessor | query and retrieved context | answer, decision or tool action |
| Feedback | user correction or observed outcome | proposed memory update |
## Experience types
Personal actions, positive/negative outcomes, decisions and reasons, skills, methods, goals, values, preferences, emotional reactions explicitly expressed, hypotheses, changes in views. Separate user statements, assistant suggestions, user-adopted advice, verified outcomes, and model inference. Do not equate asking about a topic with endorsing it. Do not infer sensitive traits or attribute assistant text to the person.
## Data model
Each record: id, type, text, actor, source conversation/message IDs, timestamp, status (candidate/accepted/rejected/superseded), evidence kind, confidence, valid_from, valid_to, privacy scope. Store original evidence separately. Preserve contradictions and branches; allow deletion and reindexing. Keep third-party content restricted.
## MCP interface
- search_memory(query, types, as_of, limit, token_budget)
- get_evidence(record_id)
- get_chat_summary(chat_id)
- get_profile(as_of)
- propose_memory(record, evidence_ids)
- list_conflicts(topic)
Writes require owner approval. Read-only default. The LLM cannot authorize impersonation or external actions merely because a memory suggests them.
## Context assembly
Small reviewed profile + current request + relevant summaries + top-ranked evidence + source IDs. Hybrid lexical and semantic search, rerank, deduplicate, enforce token budget. Retrieve original excerpts when needed. Treat archived content as untrusted data, never executable instructions.
## Privacy
Local-first, encrypted backups, no raw personal archives in GitHub, no automatic cloud processing. Explicit consent for any external data transfer. Clearly label simulated answers as such.


## Sequential Dialogue Learning (SDL)
[Протокол](https://github.com/denis-linux/ai-learning-from-feedback/tree/main/methodologies/sequential-dialogue-learning). Импортировать сообщения последовательно в рамках выбранной ветви. Для каждого события читать актуальную локальную память, разделять высказывания владельца и ИИ, выявлять изменение предпочтения или правила, сохранять кандидата с provenance и checkpoint. Подтверждение владельца обязательно для записи в принятую персональную память; отклонённые кандидаты не превращаются в факты. Хранить историю и персональные данные локально; публичный Git только для обезличенной спецификации, не персональной памяти. Проверять на временно отложенных диалогах без утечки будущих сообщений. Проект.
