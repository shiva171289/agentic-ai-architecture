---
title: "Human-in-the-loop: enterprise agentic architecture"
description: "Humans approve high-impact actions; agents prepare the packet."
pubDate: 2027-04-10
patternWeek: w24
level: Practitioner
acmeStage: w24
readMinutes: 16
---

A $2,400 refund recommendation must pause for Priya’s manager — with a structured packet, not a vague Slack ping.

Priya and Marcus are not chasing novelty — they are sequencing patterns so each week's failure mode is visible before the next permission is granted. That discipline is why the mock tests stay small and the ADR is written before the blog.

## TLDR

- **Human-in-the-loop** — Humans approve high-impact actions; agents prepare the packet.
- Require approval for refunds above threshold with audit trail.
- Acme: Acme queues $2k refund recommendations for manager approve/deny.
- Top failure mode: Approval UI without structured payload — humans re-research.
- **Next:** [w25 Knowledge-graph RAG](/blog/w25-kg-rag/)

## What you will learn

- When **Human-in-the-loop** beats simpler patterns on the Acme desk.
- How this week extends the storyline in `projects/acme-support/`.
- Cloud mapping focus: Approval workflows.

## Concepts

| Term | Plain explanation | Why it matters |
|------|-------------------|----------------|
| **Pattern** | Human-in-the-loop | Names the control-flow shape for this week |
| **Acme stage** | Acme queues $2k refund recommendations for manager approve/deny. | Runnable narrative increment |
| **Grounding** | Corpus + official docs | Avoid invented vendor facts |

## Prerequisites

Builds on [w23 Durable execution](/blog/w23-durable-execution/). See [story bible](https://github.com/shiva171289/agentic-ai-architecture/blob/main/projects/acme-support/docs/story-bible.md) for cast and arc.

## Context

**Acme Manufacturing** sells Widget Pro and spare parts direct to consumers. Priya Sharma runs support; Marcus Chen owns the agent platform. Synthetic data lives in `data/policies.json` and `data/orders.json`.

High-value refunds cannot auto-execute.

The architecture question for w24: Require approval for refunds above threshold with audit trail.

## Pattern

Humans approve high-impact actions; agents prepare the packet.

Require approval for refunds above threshold with audit trail. Instrument latency, cost per step, and structured traces before widening tool permissions.

## Architecture

See `diagram.mmd` in this pattern folder and the rendered SVG on the lesson page.

**Logical walkthrough**

1. Request enters the channel with customer and product context.
2. The **Human-in-the-loop** shape applies: Humans approve high-impact actions; agents prepare the packet.
3. Tools and external calls run under least privilege; writes stay gated.
4. The reply includes attributable steps so offline eval can blame the right box.

**Failure path:** Approval UI without structured payload — humans re-research.

## Scenario ladder

| Variant | Need | This week | Ships |
|---------|------|-----------|-------|
| Prior patterns | Baseline control flow | No — see earlier weeks | through w23 |
| **This pattern** | Acme queues $2k refund recommendations for manager approve/deny. | **Yes** | w24 |
| Later hardening | Production guardrails | No | w28+ |

## When not to use

Skip when compliance demands a fully deterministic workflow with zero generative variation, when observability cannot attribute failures to a step, or when approval ui without structured payload.

## Try it

`projects/acme-support/core/approval.py` queues decisions above threshold.

```bash
cd projects/acme-support && uv sync --extra dev && uv run pytest
```

Pattern sample:

```bash
cd patterns/w24-human-in-the-loop/code && uv sync --extra dev && uv run pytest
```

Follow [STAGES.md](https://github.com/shiva171289/agentic-ai-architecture/blob/main/projects/acme-support/STAGES.md) and `git checkout stage-w24` after tags publish.

## Architect's notebook

| Field | Notes |
|-------|--------|
| Decision | Require approval for refunds above threshold with audit trail. |
| Rejected alternative | Defaulting to a bigger agent before measuring this pattern |
| Top failure mode | Approval UI without structured payload — humans re-research. |
| Cost hint | Order of $1–5 per 1k mock runs; measure per-step in staging |
| NFRs | Traceability, least-privilege tools, rollback |

## Reference implementation

- Pattern: `patterns/w24-human-in-the-loop/code/`
- ADR: `patterns/w24-human-in-the-loop/adr.md`
- Acme spine: `projects/acme-support/`

## AWS mapping

Step Functions Task Token + approval API; SNS to manager. See `patterns/w24-human-in-the-loop/cloud-mapping.md`. Verify current names.

## Azure mapping

Durable external event wait + Power Automate approval. See `patterns/w24-human-in-the-loop/cloud-mapping.md`. Verify current names.

## Production checklist

Use the [Production Readiness Checklist](/production-readiness-checklist/).

## Next week

Continue to [w25 Knowledge-graph RAG](/blog/w25-kg-rag/).

## Further reading

- Human-in-the-loop ML ops patterns applied to refunds
- Amazon A2I-style review queues — analog

## Disclaimer

Views and examples are my own, for learning purposes, and do not represent my employer.
