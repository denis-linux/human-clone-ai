# Reuse-first audit — 2026-12-19
Status: documentation-level discovery, no installation or runtime compatibility verified. Supersedes custom implementation-first MVP route; retain existing storage as fallback.
## Candidates
- https://github.com/ngoldbla/reducto — PDF/DOCX/HTML to typed QA JSON with provenance, OpenAI-compatible endpoints. First candidate for QAE producer; verify license, exact CLI, source order, procedural questions, incremental handling and local endpoint.
- https://github.com/gokhaneraslan/llm-dataset-generator — PDF/text to QA via Ollama; fallback producer.
- https://github.com/Future-House/paper-qa and https://arxiv.org/abs/2409.13740 — scientific QA with citations, RAG comparator, not full-context QAE.
- https://github.com/jmiao24/Paper2Agent and https://arxiv.org/abs/2509.06917 — converts papers plus code into interactive scientific agents/MCP; virtual corresponding author, not proof of person-level equivalence.
- https://link.springer.com/article/10.1007/s10994-026-07036-8 — SCI-IDEA, researcher-specific scientific ideation from compressed publication facets, 100 CS researcher profiles; human/LLM ratings diverged. Code availability not established.
- https://github.com/EvoScientist/EvoScientist and https://arxiv.org/abs/2603.08127 — research agents, persistent memory, idea generation and execution. Candidate for post-MVP evolution.
- https://www.nature.com/articles/s41586-026-10644-y — Co-Scientist, hypothesis generation and refinement with expert supervision.
## Shortest revised route
1. Inspect Reducto source/license/config/schema, existing CLI and tests. Compare fallback only if blocker. Use existing local llama.cpp/Ollama endpoint, no custom HTTP client if existing CLI works.
2. Run two small synthetic PDFs via ready producer; verify source order, QA fidelity and incremental A then A+B without duplicates. Reuse storage.py only if needed; adapter only for missing contract.
3. Export complete latest experience and send to existing LLM CLI/chat for each question. No RAG by default; fail explicitly if context too small. Verify full-context payload and actual answer.
4. Real PDF pilot, compare raw corpus vs QAE vs PaperQA2; measure correctness/transfer, no optimization before working prototype.
5. Reuse SCI-IDEA method for researcher-specific next questions and EvoScientist for iterative scientific workflows where needed; Paper2Agent for executable research code, not mandatory for pure mathematics.
6. Independent verification and voluntary researcher evaluation, then feedback as new experience. Do not equate style similarity with intelligence. No outreach before concrete validated result.
## Remaining gap
No verified single project yet meets exact requirements: sequential question/answer extraction from arbitrary works, cumulative independent store, entire latest experience every request, author-specific continuation and feedback. Do not claim novelty or compatibility until tested. Only implement verified missing adapters.
