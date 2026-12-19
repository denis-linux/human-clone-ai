# Expert Connector — EC/1

Goal: one human sets goals, a digital coordinator identifies the relevant expertise and delegates to source-grounded expert assistants; human handles authorized physical actions and decisions. A functional expert model is not the person, cannot reproduce all their experience, and must not impersonate them. Employee data requires permission and approved infrastructure. Public research sources may support a clearly labeled research assistant; no inferred private thoughts.

## Flow
Question → expert registry (domains, evidence, scope, limitations) → select matching specialist(s) or abstain → load verified experience from QAE store → answer via existing local model → independent verification → result + sources + uncertainty → confirmed feedback.

## Reuse-first audit
Existing human-clone-ai storage.py and perelman/EXPERIENCE-SEED.md are the knowledge layer. AutoGen SelectorGroupChat (https://microsoft.github.io/autogen/stable/user-guide/agentchat-user-guide/selector-group-chat.html) already supplies model-based multi-agent routing; Magentic-One supplies coordinator pattern (https://www.microsoft.com/en-us/research/articles/magentic-one-a-generalist-multi-agent-system-for-solving-complex-tasks/). PaperQA and Paper2Agent are existing source-grounded candidates in REUSE-FIRST-AUDIT.md. Do not build another full orchestration framework. For the first baseline use a small deterministic registry/selector adapter with no new dependencies; compare with upstream model selection when actual corpora and model access exist.

## Acceptance
Routing: held-out questions, correct specialist, ambiguous and unknown tasks, abstention. Answering: independent correctness, citation entailment, unsupported-claim rate, latency, baseline same model without experience. No claim of human equivalence. No autonomous irreversible actions. Specialist identities are descriptive labels; answers are AI-generated.

## Delivery stages
1. Registry and deterministic routing baseline; test locally.
2. Full-text evidence extraction (existing QAE route), specialist corpus registry, existing local model integration.
3. Independent answer evaluation and multi-expert orchestration only if justified.
4. Add authorized employee roles using approved data and access controls; never publish private data.

## Small-agent handoff
Use [WORKER-PROTOCOL.md](WORKER-PROTOCOL.md): exact task, sources, allowed actions, acceptance and evidence-bearing output. No need for each specialist to independently inspect the entire archive. This is a documented interface, not a deployed delegation runtime.
