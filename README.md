# Human Clone AI

A digital human clone powered by personal experience, conversation history, semantic memory, and an MCP-enabled neural processor.

**Цель:** создать функциональную цифровую модель человека на основе его подтверждённого опыта, а не обучать новую нейросеть с нуля.

## Концепция

Экспортируем историю ChatGPT. Разделяем сообщения пользователя и ИИ. Сохраняем исходные сообщения локально и извлекаем небольшие записи опыта: действия, результаты, ошибки, решения, методологии, цели, предпочтения и изменения взглядов. Для каждого чата создаём краткие итоги. Каждая запись имеет ссылку на источник и статус подтверждения. Предложения ИИ не считаются личным опытом без подтверждения.

При новом запросе нейропроцессор через MCP получает только нужные записи из долговременной памяти. Контроллер внимания выполняет гибридный поиск, ранжирование и ограничивает размер контекста. Модель заменяема; персональная память переносима. Новые подтверждённые результаты пополняют базу без обязательного fine-tuning.

```mermaid
flowchart TD
 A[ChatGPT export] --> B[Role-aware experience extraction]
 B --> C[Evidence and chat summaries]
 C --> D[Reviewed personal memory]
 Q[User request] --> E[Attention and retrieval]
 D --> E
 E --> F[MCP-enabled neuroprocessor]
 F --> G[Response or decision]
 G --> H[Owner feedback]
 H --> D
```

## Documentation
- [RESEARCH.md](RESEARCH.md) — scientific foundations and reusable projects.
- [ARCHITECTURE.md](ARCHITECTURE.md) — functions, data contracts, memory types and MCP interface.
- [ROADMAP.md](ROADMAP.md) — experiments, implementation sequence and metrics.

## Reuse first
CoALA provides the cognitive architecture; Generative Agents provides experience retrieval and reflection; MemGPT provides bounded external memory. Evaluate OpenSelf, LifeContextOS and MemBridge as candidate implementations. Reuse [neuroprocessor](https://github.com/denis-linux/neuroprocessor), [AGI](https://github.com/denis-linux/AGI) and [methodology](https://github.com/denis-linux/methodology).

## Research status
2026-12-15: architecture and documentation-level research, not implemented or benchmarked. Evaluate decision fidelity on temporally held-out conversations and prospective owner responses; compare with the same LLM without personal memory. This is a behavioral model, not proven consciousness replication.

## Privacy
This repository contains design documents only. Never commit personal exports, databases, secrets or private conversations. Test using synthetic data first. Require explicit permission before sending personal data to external models or acting on behalf of the owner.


## Sequential Dialogue Learning
[Архитектура](ARCHITECTURE.md) дополнена последовательным извлечением опыта из чатов с сохранением происхождения, версий, checkpoint и подтверждением владельца. Проект.

## Intelligence Clone — уточнение цели 19.12.2026
Клонируем интеллектуальный опыт, не человека. Приоритетный MVP: [QAE/1](https://github.com/denis-linux/methodology/blob/main/question-answer-experience.md), один файл EXPERIENCE.md с упорядоченными вопросами и ответами, загружаемый прямо в чат. [Архитектура](RESEARCHER-CLONE.md). Без обязательного fine-tuning, MCP или RAG; результат проверить.

## Intelligence Clone — QAE/1
Клонируем интеллектуальный опыт, не человека. Приоритетный MVP: [QAE/1](https://github.com/denis-linux/methodology/blob/main/question-answer-experience.md), один EXPERIENCE.md с упорядоченными вопросами и ответами прямо в чат. [Архитектура](RESEARCHER-CLONE.md). Без обязательного fine-tuning, MCP или RAG; результат проверить.


## Expert Connector EC/1
[Concept and reuse audit](EXPERT-CONNECTOR.md). First executable baseline: `python3 expert_router.py "Что такое поток Риччи?"`; `python3 -m unittest -v test_expert_router`. Six routing tests passed on locally executed files whose Git blob hashes match the repository. Registry includes a public-publication math seed and synthetic systems fixture; no real specialist answer generation yet. Keyword matching is not semantic expertise assessment. See [EC-STATE.json](EC-STATE.json).
