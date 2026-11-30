---
title: "Agentic RAG: enterprise agentic architecture"
description: "The model decides when retrieval is worth the latency cost."
pubDate: 2027-01-16
patternWeek: w12
level: Foundation
acmeStage: w12
readMinutes: 16
---

Every turn triggered search even when Priya’s agents already pasted policy text into the thread. The agent now decides **whether** retrieval is worth the latency.

Priya and Marcus are not chasing novelty — they are sequencing patterns so each week's failure mode is visible before the next permission is granted. That discipline is why the mock tests stay small and the ADR is written before the blog.

## TLDR

- **Agentic RAG** — The model decides when retrieval is worth the latency cost.
- Let the agent skip search when the thread already has policy text attached.
- Acme: Acme adds a search gate before hybrid retrieval ships in later quarters.
- Top failure mode: Search spam — agent retrieves on every turn.
- **Next:** [w13 Memory & context engineering](/blog/w13-memory-context/)

## What you will learn

- When **Agentic RAG** beats simpler patterns on the Acme desk.
- How this week extends the storyline in `projects/acme-support/`.
- Cloud mapping focus: Knowledge Bases vs AI Search.

## Concepts

| Term | Plain explanation | Why it matters |
|------|-------------------|----------------|
| **Pattern** | Agentic RAG | Names the control-flow shape for this week |
| **Acme stage** | Acme adds a search gate before hybrid retrieval ships in later quarters. | Runnable narrative increment |
| **Grounding** | Corpus + official docs | Avoid invented vendor facts |

## Prerequisites

Builds on [w11 MCP servers](/blog/w11-mcp-servers/). See [story bible](https://github.com/shiva171289/agentic-ai-architecture/blob/main/projects/acme-support/docs/story-bible.md) for cast and arc.

## Context

**Acme Manufacturing** sells Widget Pro and spare parts direct to consumers. Priya Sharma runs support; Marcus Chen owns the agent platform. Synthetic data lives in `data/policies.json` and `data/orders.json`.

w01 retrieval always ran; agents should skip search when context suffices.

The architecture question for w12: Let the agent skip search when the thread already has policy text attached.

## Pattern

The model decides when retrieval is worth the latency cost.

Let the agent skip search when the thread already has policy text attached. Instrument latency, cost per step, and structured traces before widening tool permissions.

## Architecture

See `diagram.mmd` in this pattern folder and the rendered SVG on the lesson page.

**Logical walkthrough**

1. Request enters the channel with customer and product context.
2. The **Agentic RAG** shape applies: The model decides when retrieval is worth the latency cost.
3. Tools and external calls run under least privilege; writes stay gated.
4. The reply includes attributable steps so offline eval can blame the right box.

**Failure path:** Search spam — agent retrieves on every turn.

## Scenario ladder

| Variant | Need | This week | Ships |
|---------|------|-----------|-------|
| Prior patterns | Baseline control flow | No — see earlier weeks | through w11 |
| **This pattern** | Acme adds a search gate before hybrid retrieval ships in later quarters. | **Yes** | w12 |
| Later hardening | Production guardrails | No | w28+ |

## When not to use

Skip when compliance demands a fully deterministic workflow with zero generative variation, when observability cannot attribute failures to a step, or when search spam.

## Try it

`projects/acme-support/core/retrieval/gate.py` skips search when context already contains policy markers.

```bash
cd projects/acme-support && uv sync --extra dev && uv run pytest
```

Pattern sample:

```bash
cd patterns/w12-agentic-rag/code && uv sync --extra dev && uv run pytest
```

Follow [STAGES.md](https://github.com/shiva171289/agentic-ai-architecture/blob/main/projects/acme-support/STAGES.md) and `git checkout stage-w12` after tags publish.

## Architect's notebook

| Field | Notes |
|-------|--------|
| Decision | Let the agent skip search when the thread already has policy text attached. |
| Rejected alternative | Defaulting to a bigger agent before measuring this pattern |
| Top failure mode | Search spam — agent retrieves on every turn. |
| Cost hint | Order of $1–5 per 1k mock runs; measure per-step in staging |
| NFRs | Traceability, least-privilege tools, rollback |

## Reference implementation

- Pattern: `patterns/w12-agentic-rag/code/`
- ADR: `patterns/w12-agentic-rag/adr.md`
- Acme spine: `projects/acme-support/`

## AWS mapping

Agent decides retrieve yes/no → Bedrock KB retrieve API only when gate opens. See `patterns/w12-agentic-rag/cloud-mapping.md`. Verify current names.

## Azure mapping

Agent gate → Azure AI Search hybrid query when thread lacks policy markers. See `patterns/w12-agentic-rag/cloud-mapping.md`. Verify current names.

## Production checklist

Use the [Production Readiness Checklist](/production-readiness-checklist/).

## Next week

Continue to [w13 Memory & context engineering](/blog/w13-memory-context/).

## Further reading

- Self-RAG / Active RAG papers — when to retrieve
- AWS Bedrock Knowledge Bases agentic retrieval — verify
- Azure AI Search agentic retrieval patterns — verify

## Disclaimer

Views and examples are my own, for learning purposes, and do not represent my employer.
