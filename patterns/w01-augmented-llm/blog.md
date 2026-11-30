---
title: "Augmented LLM: the pattern most teams should ship first"
description: "Start with search-then-answer: retrieval, a clear prompt, and optional tools—before a full autonomous agent."
pubDate: 2026-10-30
patternWeek: w01
level: Foundation
acmeStage: w01
readMinutes: 12
---

When leadership asks for an “AI agent,” the safest first step is usually an **augmented LLM** (retrieval-augmented single-shot answer): find relevant text, put it in the prompt, get one answer. Optional tools come later. Think of handing a new support rep a **highlighted manual page** instead of letting them wander the warehouse alone.

## TLDR

- **Augmented LLM** = retrieve approved snippets → compose one prompt with rules → one model answer (tools optional).
- Ship this **before** ReAct loops or multi-agent designs so you can measure retrieval quality and latency.
- Acme week 1: keyword search over JSON policies, no ticket tool yet.
- Biggest failure mode: **bad retrieval → confident wrong answer** — log snippets and test golden questions.
- **Next:** [Week 2 — Prompt chaining](/blog/w02-prompt-chaining/).

## What you will learn

- How to define the smallest testable assistant architecture for enterprise FAQs.
- Which non-functional requirements (latency, cost, audit) to instrument on day one.
- How this pattern maps to Bedrock + Knowledge Bases and Azure AI Search + Foundry chat.

## Concepts

| Term | Plain explanation | Why it matters here |
|------|-------------------|---------------------|
| **Retrieval** | Fetch small text chunks from an approved doc set before calling the model | Wrong chunks dominate answer quality |
| **Augmented LLM** | One generation pass whose prompt already contains retrieved context | Cheaper and easier to test than open-ended agents |
| **Tool** | Callable function (ticket create, order lookup) with fixed permissions | Add only after the Q&A path is stable |
| **RAG** | Retrieval-augmented generation — search, then answer | Industry label for this week’s pattern |

## Prerequisites

None. If vocabulary is new, read [Start Here](/start-here/) first.

## Context

**Acme Manufacturing** (fictional) sells hardware online. They want natural-language answers from public product docs, with a path to create support tickets later. The architecture question: what is the **smallest** system we can test, observe, and afford?

## Pattern

Follow this recipe (fixed order):

1. **Retrieve** snippets from an approved document set (keyword or vector search).
2. **Compose** one user message that includes those snippets and clear answer rules (“cite the doc”, “say I don’t know if missing”).
3. **Generate** a single model reply (or a short chain: classify → answer).
4. **Optionally call tools** with tight permissions and approval rules.

Add ReAct loops or multi-agent setups only when metrics show this single pass is not enough.

## Architecture

The diagram above this article shows the logical flow:

- **User** asks a question; an **orchestrator** (your code or a small service) owns the request.
- **Retrieval** returns snippets from the approved corpus (keyword in week 1).
- **LLM** reads the composed prompt (snippets + rules) and returns one answer.
- **Tools** sit behind the orchestrator with least privilege — unused in Acme stage w01.

On AWS, the orchestrator is often Lambda in front of Bedrock Knowledge Bases and `InvokeModel`. On Azure, Functions + AI Search + chat deployment follow the same shape.

## Scenario ladder (retrieval)

Week 1 implements **keyword** retrieval only. See the full [retrieval ladder on GitHub](https://github.com/shiva171289/agentic-ai-architecture/blob/main/content/topics/retrieval-ladder.md): dense, BM25, hybrid, and agentic variants ship in later weeks (w12+). Code lives in `projects/acme-support/core/retrieval/`.

## When not to use

Skip this as the main product when:

- The task needs many branching tool calls or long-running planning.
- Compliance requires fully deterministic output with zero generative variation.
- Search indexes are stale and nobody owns refresh.

Fix data and process first—or use a workflow engine instead of a bigger prompt.

## Try it

**Stage w01** in the [Acme Support project](https://github.com/shiva171289/agentic-ai-architecture/tree/main/projects/acme-support): load synthetic policies from `data/policies.json`, run simple keyword retrieval, and answer FAQs with a fixed system prompt. Ticket creation stays disabled until a later week.

Check out the frozen week snapshot: `git fetch --tags && git checkout stage-w01`.

To run tests locally:

```bash
cd projects/acme-support && uv sync --extra dev && uv run pytest
```

See [STAGES.md on GitHub](https://github.com/shiva171289/agentic-ai-architecture/blob/main/projects/acme-support/STAGES.md) for the week-by-week changelog.

## Architect's notebook

| Field | Notes |
|-------|--------|
| Decision | Ship augmented LLM before any agent loop for Acme tier-1 FAQs |
| Rejected alternative | Full ReAct agent on day one — harder to test and observe |
| Top failure mode | Wrong retrieval → confident wrong answer |
| Cost hint | Roughly $0.50–$2 per 1k FAQ turns (one small model call + search) |
| NFRs | p95 latency under ~3s; accurate policy quotes; log which snippets were used |

## Reference implementation

- **Pattern sample:** [`patterns/w01-augmented-llm/code/`](https://github.com/shiva171289/agentic-ai-architecture/tree/main/patterns/w01-augmented-llm/code) — minimal isolated demo
- **Acme spine:** [`projects/acme-support/`](https://github.com/shiva171289/agentic-ai-architecture/tree/main/projects/acme-support) — same idea with JSON policy data

Tests run without cloud API keys.

## AWS mapping

Typical services (verify names in current docs):

- **Amazon Bedrock** for generation
- **Knowledge Bases** for managed RAG over S3 or OpenSearch
- **Lambda** (or **AgentCore Gateway**) for tools with scoped IAM
- **Bedrock Guardrails** for output filtering

Flow: API Gateway → orchestrator Lambda → retrieve → `InvokeModel` → optional tool Lambda.

## Azure mapping

Typical services (verify names in current docs):

- **Azure OpenAI** or **Foundry** chat deployments
- **Azure AI Search** for hybrid retrieval
- **Azure Functions** for tools with managed identity
- **Content Safety / Prompt Shields** for scanning

Flow: APIM → Functions orchestrator → search → chat completion → optional tool function.

## Production checklist

Before production, walk the [Production Readiness Checklist](/production-readiness-checklist/)—golden tests, tool permissions, tracing, cost caps, rollback.

## Further reading

- Anthropic — building effective agents (pattern maturity ladder)
- AWS Bedrock and Azure Foundry documentation (verify current service names)

## Next week

Continue with [Week 2 — Prompt chaining](/blog/w02-prompt-chaining/): classify intent before you answer, still without a full agent loop.

## Disclaimer

Views and examples are my own, for learning purposes, and do not represent my employer.