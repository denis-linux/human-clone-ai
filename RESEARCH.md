# Research — 2026-12-15
## Method
Define the target behavior; decompose it using existing scientific architectures; locate reusable implementations; verify documentation, licenses, and data flow; test candidates against identical benchmarks; implement only missing functions. Record negative results and uncertainties.
## Scientific foundations
- [CoALA](https://arxiv.org/abs/2309.02427): working, episodic, semantic and procedural memory; decision loop and action space.
- [Generative Agents](https://arxiv.org/abs/2304.03442): experience stream, retrieval by relevance/recency/importance, reflection and planning. [Code](https://github.com/joonspk-research/generative_agents).
- [Generative Agent Simulations of 1,000 People](https://arxiv.org/abs/2411.10109): interview-conditioned behavioral simulation, not consciousness replication. Reported GSS accuracy normalized to participants' own retest accuracy was 85%.
- [MemGPT](https://arxiv.org/abs/2310.08560): external memory and bounded active context.
- [LongMemEval](https://arxiv.org/abs/2410.10813): extraction, cross-session reasoning, temporal reasoning, updates and abstention.
- [Official ChatGPT export](https://help.openai.com/en/articles/7260999-exporting-your-chatgpt-history-and-data).
## Candidate implementations
Documentation-level research only; no installation or runtime verification yet. Confirm availability, license and interfaces before integration.
| Project | Reuse candidate |
|---|---|
| [OpenSelf](https://github.com/Open-Self/Open-Self) | Personal memory, hybrid retrieval, MCP |
| [LifeContextOS](https://github.com/EverlastingAI-Official/LifeContextOS) | Personal archive and evidence extraction |
| [MemBridge](https://github.com/chinchoooo/membridge) | Conversation import and knowledge graph |
| [DITTO](https://github.com/sansalgo/ditto) | Speaker-specific personality extraction |
| [TimeLayer](https://github.com/timelayer/timelayer) | Hierarchical temporal summaries |
| [Graphiti](https://github.com/getzep/graphiti) | Temporal graph, optional |
| [Letta](https://github.com/letta-ai/letta) | External agent memory |
| [Mem0](https://github.com/mem0ai/mem0) | Memory extraction and retrieval |
| [llama.cpp](https://github.com/ggml-org/llama.cpp) | Local inference |
| [MCP Python SDK](https://github.com/modelcontextprotocol/python-sdk) | Memory tools interface |
| [SQLite FTS5](https://www.sqlite.org/fts5.html) | Lexical retrieval and storage |
| [Neuroprocessor](https://github.com/denis-linux/neuroprocessor) | Existing MCP client and local inference |
| [AGI](https://github.com/denis-linux/AGI) | Functional processors, attention and escalation |
| [Methodology](https://github.com/denis-linux/methodology) | Procedural knowledge and experience mining |
Start with end-to-end trials of OpenSelf, LifeContextOS and MemBridge; choose one memory backend, not all. Fall back to SQLite + FTS5 + multilingual embeddings + MCP if candidates fail.

## QAE/1 — direct-context baseline (19.12.2026)
Исследовательская гипотеза: упорядоченные пары вопрос/ответ из работ полезнее простого корпуса для продолжения задач. Сначала прямое in-context предоставление опыта, не fine-tuning. Сравнить no context / original works / QAE с равным бюджетом и независимыми задачами. Отдельно измерить потерю доказательств, зависимостей и контекстные ограничения. Новые внешние источники не проверялись, эксперимент не выполнен. [Протокол](https://github.com/denis-linux/methodology/blob/main/question-answer-experience.md).

## QAE/1 — direct-context baseline (19.12.2026)
Гипотеза: упорядоченные пары вопрос/ответ полезнее простого корпуса для продолжения задач. Сначала прямое in-context предоставление опыта, не fine-tuning. Сравнить no context / original works / QAE с равным бюджетом и независимыми задачами. Измерить потерю доказательств, зависимостей и ограничения контекста. Новые внешние источники не проверялись, эксперимент не выполнен. [Протокол](https://github.com/denis-linux/methodology/blob/main/question-answer-experience.md).

## Reuse-first audit (19.12.2026)
[Candidate implementations and revised route](REUSE-FIRST-AUDIT.md): Reducto, Paper2Agent, SCI-IDEA, EvoScientist and PaperQA2. Documentation-level only. Inspect and run ready components before developing custom ones.
