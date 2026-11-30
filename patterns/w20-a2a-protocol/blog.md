---
title: "Agent-to-agent (A2A): enterprise agentic architecture"
description: "Agent-to-agent messages need schemas, correlation IDs, and timeouts."
pubDate: 2027-03-13
patternWeek: w20
level: Practitioner
acmeStage: w20
readMinutes: 16
---

Policy and logistics agents live in separate services. Untyped strings caused mismatched part SKUs last sprint.

Priya and Marcus are not chasing novelty — they are sequencing patterns so each week's failure mode is visible before the next permission is granted. That discipline is why the mock tests stay small and the ADR is written before the blog.

## TLDR

- **Agent-to-agent (A2A)** — Agent-to-agent messages need schemas, correlation IDs, and timeouts.
- Post typed messages between PolicyAgent and LogisticsAgent APIs.
- Acme: Acme defines `RequestParts` and `PartsQuote` message contracts.
- Top failure mode: Untyped strings — agents misparse each other's outputs.
- **Next:** [w21 Event-driven agents](/blog/w21-event-driven-agents/)

## What you will learn

- When **Agent-to-agent (A2A)** beats simpler patterns on the Acme desk.
- How this week extends the storyline in `projects/acme-support/`.
- Cloud mapping focus: Inter-agent APIs.

## Concepts

| Term | Plain explanation | Why it matters |
|------|-------------------|----------------|
| **Pattern** | Agent-to-agent (A2A) | Names the control-flow shape for this week |
| **Acme stage** | Acme defines `RequestParts` and `PartsQuote` message contracts. | Runnable narrative increment |
| **Grounding** | Corpus + official docs | Avoid invented vendor facts |

## Prerequisites

Builds on [w19 Long-running background agents](/blog/w19-long-running-background-agents/). See [story bible](https://github.com/shiva171289/agentic-ai-architecture/blob/main/projects/acme-support/docs/story-bible.md) for cast and arc.

## Context

**Acme Manufacturing** sells Widget Pro and spare parts direct to consumers. Priya Sharma runs support; Marcus Chen owns the agent platform. Synthetic data lives in `data/policies.json` and `data/orders.json`.

Agents split across services; strings caused SKU mismatches.

The architecture question for w20: Post typed messages between PolicyAgent and LogisticsAgent APIs.

## Pattern

Agent-to-agent messages need schemas, correlation IDs, and timeouts.

Post typed messages between PolicyAgent and LogisticsAgent APIs. Instrument latency, cost per step, and structured traces before widening tool permissions.

## Architecture

See `diagram.mmd` in this pattern folder and the rendered SVG on the lesson page.

**Logical walkthrough**

1. Request enters the channel with customer and product context.
2. The **Agent-to-agent (A2A)** shape applies: Agent-to-agent messages need schemas, correlation IDs, and timeouts.
3. Tools and external calls run under least privilege; writes stay gated.
4. The reply includes attributable steps so offline eval can blame the right box.

**Failure path:** Untyped strings — agents misparse each other's outputs.

## Scenario ladder

| Variant | Need | This week | Ships |
|---------|------|-----------|-------|
| Prior patterns | Baseline control flow | No — see earlier weeks | through w19 |
| **This pattern** | Acme defines `RequestParts` and `PartsQuote` message contracts. | **Yes** | w20 |
| Later hardening | Production guardrails | No | w28+ |

## When not to use

Skip when compliance demands a fully deterministic workflow with zero generative variation, when observability cannot attribute failures to a step, or when untyped strings.

## Try it

`projects/acme-support/core/a2a.py` defines `RequestParts` and `PartsQuote` messages.

```bash
cd projects/acme-support && uv sync --extra dev && uv run pytest
```

Pattern sample:

```bash
cd patterns/w20-a2a-protocol/code && uv sync --extra dev && uv run pytest
```

Follow [STAGES.md](https://github.com/shiva171289/agentic-ai-architecture/blob/main/projects/acme-support/STAGES.md) and `git checkout stage-w20` after tags publish.

## Architect's notebook

| Field | Notes |
|-------|--------|
| Decision | Post typed messages between PolicyAgent and LogisticsAgent APIs. |
| Rejected alternative | Defaulting to a bigger agent before measuring this pattern |
| Top failure mode | Untyped strings — agents misparse each other's outputs. |
| Cost hint | Order of $1–5 per 1k mock runs; measure per-step in staging |
| NFRs | Traceability, least-privilege tools, rollback |

## Reference implementation

- Pattern: `patterns/w20-a2a-protocol/code/`
- ADR: `patterns/w20-a2a-protocol/adr.md`
- Acme spine: `projects/acme-support/`

## AWS mapping

API Gateway + EventBridge between agent Lambdas with JSON schema validation. See `patterns/w20-a2a-protocol/cloud-mapping.md`. Verify current names.

## Azure mapping

Service Bus or HTTP APIs between Foundry agents with schema registry. See `patterns/w20-a2a-protocol/cloud-mapping.md`. Verify current names.

## Production checklist

Use the [Production Readiness Checklist](/production-readiness-checklist/).

## Next week

Continue to [w21 Event-driven agents](/blog/w21-event-driven-agents/).

## Further reading

- Google A2A protocol announcement — typed agent messages
- JSON Schema for inter-agent contracts

## Disclaimer

Views and examples are my own, for learning purposes, and do not represent my employer.
