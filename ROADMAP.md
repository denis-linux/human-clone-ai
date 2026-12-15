# Implementation and evaluation
1. Export ChatGPT data and inspect local JSON structure. Use synthetic fixtures first, including branches and user/assistant contradictions.
2. Trial candidate importers and memory systems. Verify licenses, Russian-language support, portability, data deletion and MCP compatibility.
3. Build only missing adapters: role-preserving import, evidence extraction, summaries, review, hybrid retrieval and MCP.
4. Connect existing neuroprocessor / llama.cpp; start with one tool-capable model and one memory backend.
5. Compare model-only, profile-only, lexical RAG, hybrid RAG, and reviewed typed-memory RAG with equal context budgets.
6. Chronological train/test split (first 80%, last 20%); hold out complete chats, avoid leakage via later summaries. Ask the owner to answer genuinely new questions as an additional prospective test.
7. Measure retrieval recall@k, source attribution, hallucination and abstention, role attribution errors, temporal consistency, decision agreement, owner-rated usefulness, latency, RAM/VRAM, tokens. Distinguish style imitation from decision fidelity.
8. Add incremental import and approved updates; compare performance before and after each change.
## Hypothesis
A replaceable LLM with evidence-grounded personal memory can approximate selected aspects of a person's decisions better than the same model without personal memory. This is testable; it does not establish identity or consciousness.
