---
title: "Event-driven agents: enterprise agentic architecture"
description: "Event-driven agents wake on bus events instead of chat turns only."
pubDate: 2027-03-20
patternWeek: w21
level: Practitioner
acmeStage: w21
readMinutes: 16
---

Support automations should wake on `ticket.created`, not only on chat turns.

Priya and Marcus are not chasing novelty — they are sequencing patterns so each week's failure mode is visible before the next permission is granted. That discipline is why the mock tests stay small and the ADR is written before the blog.

## TLDR

- **Event-driven agents** — Event-driven agents wake on bus events instead of chat turns only.
- Trigger workflow when `ticket.created` fires with severity metadata.
- Acme: Acme subscribes support automations to ticket-created events.
- Top failure mode: Double processing without idempotent consumers.
- **Next:** [w22 Saga & compensation](/blog/w22-saga-compensation/)

## What you will learn

- When **Event-driven agents** beats simpler patterns on the Acme desk.
- How this week extends the storyline in `projects/acme-support/`.
- Cloud mapping focus: EventBridge vs Event Grid.

## Concepts

| Term | Plain explanation | Why it matters |
|------|-------------------|----------------|
| **Pattern** | Event-driven agents | Names the control-flow shape for this week |
| **Acme stage** | Acme subscribes support automations to ticket-created events. | Runnable narrative increment |
| **Grounding** | Corpus + official docs | Avoid invented vendor facts |

## Prerequisites

Builds on [w20 A2A protocol](/blog/w20-a2a-protocol/). See [story bible](https://github.com/shiva171289/agentic-ai-architecture/blob/main/projects/acme-support/docs/story-bible.md) for cast and arc.

## Context

**Acme Manufacturing** sells Widget Pro and spare parts direct to consumers. Priya Sharma runs support; Marcus Chen owns the agent platform. Synthetic data lives in `data/policies.json` and `data/orders.json`.

Chat-only triggers miss ticket backlog events.

The architecture question for w21: Trigger workflow when `ticket.created` fires with severity metadata.

## Pattern

Event-driven agents wake on bus events instead of chat turns only.

Trigger workflow when `ticket.created` fires with severity metadata. Instrument latency, cost per step, and structured traces before widening tool permissions.

## Architecture

See `diagram.mmd` in this pattern folder and the rendered SVG on the lesson page.

**Logical walkthrough**

1. Request enters the channel with customer and product context.
2. The **Event-driven agents** shape applies: Event-driven agents wake on bus events instead of chat turns only.
3. Tools and external calls run under least privilege; writes stay gated.
4. The reply includes attributable steps so offline eval can blame the right box.

**Failure path:** Double processing without idempotent consumers.

## Scenario ladder

| Variant | Need | This week | Ships |
|---------|------|-----------|-------|
| Prior patterns | Baseline control flow | No — see earlier weeks | through w20 |
| **This pattern** | Acme subscribes support automations to ticket-created events. | **Yes** | w21 |
| Later hardening | Production guardrails | No | w28+ |

## When not to use

Skip when compliance demands a fully deterministic workflow with zero generative variation, when observability cannot attribute failures to a step, or when double processing without idempotent consumers..

## Try it

`projects/acme-support/core/events.py` idempotent consumer for ticket events.

```bash
cd projects/acme-support && uv sync --extra dev && uv run pytest
```

Pattern sample:

```bash
cd patterns/w21-event-driven-agents/code && uv sync --extra dev && uv run pytest
```

Follow [STAGES.md](https://github.com/shiva171289/agentic-ai-architecture/blob/main/projects/acme-support/STAGES.md) and `git checkout stage-w21` after tags publish.

## Architect's notebook

| Field | Notes |
|-------|--------|
| Decision | Trigger workflow when `ticket.created` fires with severity metadata. |
| Rejected alternative | Defaulting to a bigger agent before measuring this pattern |
| Top failure mode | Double processing without idempotent consumers. |
| Cost hint | Order of $1–5 per 1k mock runs; measure per-step in staging |
| NFRs | Traceability, least-privilege tools, rollback |

## Reference implementation

- Pattern: `patterns/w21-event-driven-agents/code/`
- ADR: `patterns/w21-event-driven-agents/adr.md`
- Acme spine: `projects/acme-support/`

## AWS mapping

EventBridge rule on ticket.created → AgentCore / Step Functions entry. See `patterns/w21-event-driven-agents/cloud-mapping.md`. Verify current names.

## Azure mapping

Event Grid subscription → Functions → agent workflow. See `patterns/w21-event-driven-agents/cloud-mapping.md`. Verify current names.

## Production checklist

Use the [Production Readiness Checklist](/production-readiness-checklist/).

## Next week

Continue to [w22 Saga & compensation](/blog/w22-saga-compensation/).

## Further reading

- AWS EventBridge agent trigger patterns
- Azure Event Grid idempotent consumers

## Disclaimer

Views and examples are my own, for learning purposes, and do not represent my employer.
