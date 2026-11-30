---
title: "Saga & compensation: enterprise agentic architecture"
description: "Sagas pair forward steps with compensating actions when a step fails."
pubDate: 2027-03-27
patternWeek: w22
level: Practitioner
acmeStage: w22
readMinutes: 16
---

Refund + reship succeeded until warehouse reported zero stock. Finance needs compensation — undo payment capture when ship fails.

Priya and Marcus are not chasing novelty — they are sequencing patterns so each week's failure mode is visible before the next permission is granted. That discipline is why the mock tests stay small and the ADR is written before the blog.

## TLDR

- **Saga & compensation** — Sagas pair forward steps with compensating actions when a step fails.
- Model refund + reship as saga with explicit undo for payment capture.
- Acme: Acme saga refunds payment then cancels shipment on inventory failure.
- Top failure mode: Partial refund without compensation — money and inventory diverge.
- **Next:** [w23 Durable execution](/blog/w23-durable-execution/)

## What you will learn

- When **Saga & compensation** beats simpler patterns on the Acme desk.
- How this week extends the storyline in `projects/acme-support/`.
- Cloud mapping focus: Step Functions sagas.

## Concepts

| Term | Plain explanation | Why it matters |
|------|-------------------|----------------|
| **Pattern** | Saga & compensation | Names the control-flow shape for this week |
| **Acme stage** | Acme saga refunds payment then cancels shipment on inventory failure. | Runnable narrative increment |
| **Grounding** | Corpus + official docs | Avoid invented vendor facts |

## Prerequisites

Builds on [w21 Event-driven agents](/blog/w21-event-driven-agents/). See [story bible](https://github.com/shiva171289/agentic-ai-architecture/blob/main/projects/acme-support/docs/story-bible.md) for cast and arc.

## Context

**Acme Manufacturing** sells Widget Pro and spare parts direct to consumers. Priya Sharma runs support; Marcus Chen owns the agent platform. Synthetic data lives in `data/policies.json` and `data/orders.json`.

Refund + reship spans payment and warehouse.

The architecture question for w22: Model refund + reship as saga with explicit undo for payment capture.

## Pattern

Sagas pair forward steps with compensating actions when a step fails.

Model refund + reship as saga with explicit undo for payment capture. Instrument latency, cost per step, and structured traces before widening tool permissions.

## Architecture

See `diagram.mmd` in this pattern folder and the rendered SVG on the lesson page.

**Logical walkthrough**

1. Request enters the channel with customer and product context.
2. The **Saga & compensation** shape applies: Sagas pair forward steps with compensating actions when a step fails.
3. Tools and external calls run under least privilege; writes stay gated.
4. The reply includes attributable steps so offline eval can blame the right box.

**Failure path:** Partial refund without compensation — money and inventory diverge.

## Scenario ladder

| Variant | Need | This week | Ships |
|---------|------|-----------|-------|
| Prior patterns | Baseline control flow | No — see earlier weeks | through w21 |
| **This pattern** | Acme saga refunds payment then cancels shipment on inventory failure. | **Yes** | w22 |
| Later hardening | Production guardrails | No | w28+ |

## When not to use

Skip when compliance demands a fully deterministic workflow with zero generative variation, when observability cannot attribute failures to a step, or when partial refund without compensation.

## Try it

`projects/acme-support/core/saga.py` forward steps paired with compensators.

```bash
cd projects/acme-support && uv sync --extra dev && uv run pytest
```

Pattern sample:

```bash
cd patterns/w22-saga-compensation/code && uv sync --extra dev && uv run pytest
```

Follow [STAGES.md](https://github.com/shiva171289/agentic-ai-architecture/blob/main/projects/acme-support/STAGES.md) and `git checkout stage-w22` after tags publish.

## Architect's notebook

| Field | Notes |
|-------|--------|
| Decision | Model refund + reship as saga with explicit undo for payment capture. |
| Rejected alternative | Defaulting to a bigger agent before measuring this pattern |
| Top failure mode | Partial refund without compensation — money and inventory diverge. |
| Cost hint | Order of $1–5 per 1k mock runs; measure per-step in staging |
| NFRs | Traceability, least-privilege tools, rollback |

## Reference implementation

- Pattern: `patterns/w22-saga-compensation/code/`
- ADR: `patterns/w22-saga-compensation/adr.md`
- Acme spine: `projects/acme-support/`

## AWS mapping

Step Functions saga with compensating Lambda for payment void. See `patterns/w22-saga-compensation/cloud-mapping.md`. Verify current names.

## Azure mapping

Durable Functions saga with compensation activities. See `patterns/w22-saga-compensation/cloud-mapping.md`. Verify current names.

## Production checklist

Use the [Production Readiness Checklist](/production-readiness-checklist/).

## Next week

Continue to [w23 Durable execution](/blog/w23-durable-execution/).

## Further reading

- Microservices sagas — forward + compensate
- AWS Step Functions saga pattern docs

## Disclaimer

Views and examples are my own, for learning purposes, and do not represent my employer.
