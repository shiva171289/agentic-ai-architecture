---
title: "Memory & context engineering: enterprise agentic architecture"
description: "Memory engineering is what you keep, what you forget, and what you summarize."
pubDate: 2027-01-23
patternWeek: w13
level: Foundation
acmeStage: w13
readMinutes: 16
---

Jordan opens a second ticket the same week. Without memory, the bot asks for ORD-2044 again. Marcus stores a rolling summary and trims when the token budget is tight — **Acme v1** closes here.

Priya and Marcus are not chasing novelty — they are sequencing patterns so each week's failure mode is visible before the next permission is granted. That discipline is why the mock tests stay small and the ADR is written before the blog.

## TLDR

- **Memory & context engineering** — Memory engineering is what you keep, what you forget, and what you summarize.
- Store customer thread summary + last N messages; summarize when token budget is exceeded.
- Acme: Acme persists thread summary for returning customers on the support portal.
- Top failure mode: Unbounded context — cost and hallucinated history.
- **Next:** [w14 Q1 retrospective + design challenge](/blog/w14-q1-retrospective/)

## What you will learn

- When **Memory & context engineering** beats simpler patterns on the Acme desk.
- How this week extends the storyline in `projects/acme-support/`.
- Cloud mapping focus: AgentCore Memory vs Foundry threads.

## Concepts

| Term | Plain explanation | Why it matters |
|------|-------------------|----------------|
| **Pattern** | Memory & context engineering | Names the control-flow shape for this week |
| **Acme stage** | Acme persists thread summary for returning customers on the support portal. | Runnable narrative increment |
| **Grounding** | Corpus + official docs | Avoid invented vendor facts |

## Prerequisites

Builds on [w12 Agentic RAG](/blog/w12-agentic-rag/). See [story bible](https://github.com/shiva171289/agentic-ai-architecture/blob/main/projects/acme-support/docs/story-bible.md) for cast and arc.

## Context

**Acme Manufacturing** sells Widget Pro and spare parts direct to consumers. Priya Sharma runs support; Marcus Chen owns the agent platform. Synthetic data lives in `data/policies.json` and `data/orders.json`.

w12 gates retrieval; memory decides what persists across sessions.

The architecture question for w13: Store customer thread summary + last N messages; summarize when token budget is exceeded.

## Pattern

Memory engineering is what you keep, what you forget, and what you summarize.

Store customer thread summary + last N messages; summarize when token budget is exceeded. Instrument latency, cost per step, and structured traces before widening tool permissions.

## Architecture

See `diagram.mmd` in this pattern folder and the rendered SVG on the lesson page.

**Logical walkthrough**

1. Request enters the channel with customer and product context.
2. The **Memory & context engineering** shape applies: Memory engineering is what you keep, what you forget, and what you summarize.
3. Tools and external calls run under least privilege; writes stay gated.
4. The reply includes attributable steps so offline eval can blame the right box.

**Failure path:** Unbounded context — cost and hallucinated history.

## Scenario ladder

| Variant | Need | This week | Ships |
|---------|------|-----------|-------|
| Prior patterns | Baseline control flow | No — see earlier weeks | through w12 |
| **This pattern** | Acme persists thread summary for returning customers on the support portal. | **Yes** | w13 |
| Later hardening | Production guardrails | No | w28+ |

## When not to use

Skip when compliance demands a fully deterministic workflow with zero generative variation, when observability cannot attribute failures to a step, or when unbounded context.

## Try it

`projects/acme-support/core/memory.py` persists thread summary + last N turns; tag `v1`.

```bash
cd projects/acme-support && uv sync --extra dev && uv run pytest
```

Pattern sample:

```bash
cd patterns/w13-memory-context/code && uv sync --extra dev && uv run pytest
```

Follow [STAGES.md](https://github.com/shiva171289/agentic-ai-architecture/blob/main/projects/acme-support/STAGES.md) and `git checkout stage-w13` after tags publish.

## Architect's notebook

| Field | Notes |
|-------|--------|
| Decision | Store customer thread summary + last N messages; summarize when token budget is exceeded. |
| Rejected alternative | Defaulting to a bigger agent before measuring this pattern |
| Top failure mode | Unbounded context — cost and hallucinated history. |
| Cost hint | Order of $1–5 per 1k mock runs; measure per-step in staging |
| NFRs | Traceability, least-privilege tools, rollback |

## Reference implementation

- Pattern: `patterns/w13-memory-context/code/`
- ADR: `patterns/w13-memory-context/adr.md`
- Acme spine: `projects/acme-support/`

## AWS mapping

AgentCore Memory or DynamoDB thread summary + S3 transcript archive. See `patterns/w13-memory-context/cloud-mapping.md`. Verify current names.

## Azure mapping

Foundry threads + Cosmos summary document with token budget trim. See `patterns/w13-memory-context/cloud-mapping.md`. Verify current names.

## Production checklist

Use the [Production Readiness Checklist](/production-readiness-checklist/).

## Next week

Continue to [w14 Q1 retrospective + design challenge](/blog/w14-q1-retrospective/).

## Further reading

- Letta / memory engineering blog posts — summarize and trim
- AWS AgentCore Memory — verify product name
- Azure Foundry thread stores — verify limits

## Disclaimer

Views and examples are my own, for learning purposes, and do not represent my employer.
