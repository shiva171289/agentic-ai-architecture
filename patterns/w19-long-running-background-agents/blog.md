---
title: "Long-running background agents: enterprise agentic architecture"
description: "Background agents checkpoint progress and resume after restarts."
pubDate: 2027-03-06
patternWeek: w19
level: Practitioner
acmeStage: w19
readMinutes: 16
---

An overnight inventory API blipped. The case agent must checkpoint after each external call and resume without duplicating shipment.

Priya and Marcus are not chasing novelty — they are sequencing patterns so each week's failure mode is visible before the next permission is granted. That discipline is why the mock tests stay small and the ADR is written before the blog.

## TLDR

- **Long-running background agents** — Background agents checkpoint progress and resume after restarts.
- Run durable case agents with explicit checkpoint after each external call.
- Acme: Acme case agent resumes order investigation after worker restart.
- Top failure mode: Duplicate side effects after replay without idempotent tools.
- **Next:** [w20 Agent-to-agent (A2A)](/blog/w20-a2a-protocol/)

## What you will learn

- When **Long-running background agents** beats simpler patterns on the Acme desk.
- How this week extends the storyline in `projects/acme-support/`.
- Cloud mapping focus: Checkpoints / events.

## Concepts

| Term | Plain explanation | Why it matters |
|------|-------------------|----------------|
| **Pattern** | Long-running background agents | Names the control-flow shape for this week |
| **Acme stage** | Acme case agent resumes order investigation after worker restart. | Runnable narrative increment |
| **Grounding** | Corpus + official docs | Avoid invented vendor facts |

## Prerequisites

Builds on [w18 Blackboard](/blog/w18-blackboard/). See [story bible](https://github.com/shiva171289/agentic-ai-architecture/blob/main/projects/acme-support/docs/story-bible.md) for cast and arc.

## Context

**Acme Manufacturing** sells Widget Pro and spare parts direct to consumers. Priya Sharma runs support; Marcus Chen owns the agent platform. Synthetic data lives in `data/policies.json` and `data/orders.json`.

Investigations exceed one chat turn or one Lambda timeout.

The architecture question for w19: Run durable case agents with explicit checkpoint after each external call.

## Pattern

Background agents checkpoint progress and resume after restarts.

Run durable case agents with explicit checkpoint after each external call. Instrument latency, cost per step, and structured traces before widening tool permissions.

## Architecture

See `diagram.mmd` in this pattern folder and the rendered SVG on the lesson page.

**Logical walkthrough**

1. Request enters the channel with customer and product context.
2. The **Long-running background agents** shape applies: Background agents checkpoint progress and resume after restarts.
3. Tools and external calls run under least privilege; writes stay gated.
4. The reply includes attributable steps so offline eval can blame the right box.

**Failure path:** Duplicate side effects after replay without idempotent tools.

## Scenario ladder

| Variant | Need | This week | Ships |
|---------|------|-----------|-------|
| Prior patterns | Baseline control flow | No — see earlier weeks | through w18 |
| **This pattern** | Acme case agent resumes order investigation after worker restart. | **Yes** | w19 |
| Later hardening | Production guardrails | No | w28+ |

## When not to use

Skip when compliance demands a fully deterministic workflow with zero generative variation, when observability cannot attribute failures to a step, or when duplicate side effects after replay without idempotent tools..

## Try it

`projects/acme-support/core/case_agent.py` with checkpoint store.

```bash
cd projects/acme-support && uv sync --extra dev && uv run pytest
```

Pattern sample:

```bash
cd patterns/w19-long-running-background-agents/code && uv sync --extra dev && uv run pytest
```

Follow [STAGES.md](https://github.com/shiva171289/agentic-ai-architecture/blob/main/projects/acme-support/STAGES.md) and `git checkout stage-w19` after tags publish.

## Architect's notebook

| Field | Notes |
|-------|--------|
| Decision | Run durable case agents with explicit checkpoint after each external call. |
| Rejected alternative | Defaulting to a bigger agent before measuring this pattern |
| Top failure mode | Duplicate side effects after replay without idempotent tools. |
| Cost hint | Order of $1–5 per 1k mock runs; measure per-step in staging |
| NFRs | Traceability, least-privilege tools, rollback |

## Reference implementation

- Pattern: `patterns/w19-long-running-background-agents/code/`
- ADR: `patterns/w19-long-running-background-agents/adr.md`
- Acme spine: `projects/acme-support/`

## AWS mapping

AgentCore runtime long session + checkpoint after external inventory API. See `patterns/w19-long-running-background-agents/cloud-mapping.md`. Verify current names.

## Azure mapping

Durable orchestration with timers; resume without duplicate shipment. See `patterns/w19-long-running-background-agents/cloud-mapping.md`. Verify current names.

## Production checklist

Use the [Production Readiness Checklist](/production-readiness-checklist/).

## Next week

Continue to [w20 Agent-to-agent (A2A)](/blog/w20-a2a-protocol/).

## Further reading

- AWS Lambda durable functions / checkpointing — verify
- Bedrock long-running sessions on AgentCore
- Azure Durable Entities for agent state

## Disclaimer

Views and examples are my own, for learning purposes, and do not represent my employer.
