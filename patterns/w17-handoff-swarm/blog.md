---
title: "Handoff & swarm: enterprise agentic architecture"
description: "Handoffs move session state to humans or peer agents with an explicit payload."
pubDate: 2027-02-20
patternWeek: w17
level: Practitioner
acmeStage: w17
readMinutes: 16
---

Anger score spiked on ticket 8842. The bot must hand off to Sam (tier-2) with customer ID, summary, and trace — not a cold transfer.

Priya and Marcus are not chasing novelty — they are sequencing patterns so each week's failure mode is visible before the next permission is granted. That discipline is why the mock tests stay small and the ADR is written before the blog.

## TLDR

- **Handoff & swarm** — Handoffs move session state to humans or peer agents with an explicit payload.
- Define a handoff envelope: customer ID, thread summary, open actions.
- Acme: Acme hands high-anger threads to human tier-2 with full trace attached.
- Top failure mode: Context loss at handoff — human starts cold.
- **Next:** [w18 Blackboard](/blog/w18-blackboard/)

## What you will learn

- When **Handoff & swarm** beats simpler patterns on the Acme desk.
- How this week extends the storyline in `projects/acme-support/`.
- Cloud mapping focus: Session handoff.

## Concepts

| Term | Plain explanation | Why it matters |
|------|-------------------|----------------|
| **Pattern** | Handoff & swarm | Names the control-flow shape for this week |
| **Acme stage** | Acme hands high-anger threads to human tier-2 with full trace attached. | Runnable narrative increment |
| **Grounding** | Corpus + official docs | Avoid invented vendor facts |

## Prerequisites

Builds on [w16 Hierarchical teams](/blog/w16-hierarchical-teams/). See [story bible](https://github.com/shiva171289/agentic-ai-architecture/blob/main/projects/acme-support/docs/story-bible.md) for cast and arc.

## Context

**Acme Manufacturing** sells Widget Pro and spare parts direct to consumers. Priya Sharma runs support; Marcus Chen owns the agent platform. Synthetic data lives in `data/policies.json` and `data/orders.json`.

Automated paths fail on high-anger or policy edge cases.

The architecture question for w17: Define a handoff envelope: customer ID, thread summary, open actions.

## Pattern

Handoffs move session state to humans or peer agents with an explicit payload.

Define a handoff envelope: customer ID, thread summary, open actions. Instrument latency, cost per step, and structured traces before widening tool permissions.

## Architecture

See `diagram.mmd` in this pattern folder and the rendered SVG on the lesson page.

**Logical walkthrough**

1. Request enters the channel with customer and product context.
2. The **Handoff & swarm** shape applies: Handoffs move session state to humans or peer agents with an explicit payload.
3. Tools and external calls run under least privilege; writes stay gated.
4. The reply includes attributable steps so offline eval can blame the right box.

**Failure path:** Context loss at handoff — human starts cold.

## Scenario ladder

| Variant | Need | This week | Ships |
|---------|------|-----------|-------|
| Prior patterns | Baseline control flow | No — see earlier weeks | through w16 |
| **This pattern** | Acme hands high-anger threads to human tier-2 with full trace attached. | **Yes** | w17 |
| Later hardening | Production guardrails | No | w28+ |

## When not to use

Skip when compliance demands a fully deterministic workflow with zero generative variation, when observability cannot attribute failures to a step, or when context loss at handoff.

## Try it

`projects/acme-support/core/handoff.py` builds the handoff envelope.

```bash
cd projects/acme-support && uv sync --extra dev && uv run pytest
```

Pattern sample:

```bash
cd patterns/w17-handoff-swarm/code && uv sync --extra dev && uv run pytest
```

Follow [STAGES.md](https://github.com/shiva171289/agentic-ai-architecture/blob/main/projects/acme-support/STAGES.md) and `git checkout stage-w17` after tags publish.

## Architect's notebook

| Field | Notes |
|-------|--------|
| Decision | Define a handoff envelope: customer ID, thread summary, open actions. |
| Rejected alternative | Defaulting to a bigger agent before measuring this pattern |
| Top failure mode | Context loss at handoff — human starts cold. |
| Cost hint | Order of $1–5 per 1k mock runs; measure per-step in staging |
| NFRs | Traceability, least-privilege tools, rollback |

## Reference implementation

- Pattern: `patterns/w17-handoff-swarm/code/`
- ADR: `patterns/w17-handoff-swarm/adr.md`
- Acme spine: `projects/acme-support/`

## AWS mapping

Handoff payload to Amazon Connect / custom tier-2 API with trace S3 URI. See `patterns/w17-handoff-swarm/cloud-mapping.md`. Verify current names.

## Azure mapping

Handoff to Dynamics / custom API with Application Insights correlation. See `patterns/w17-handoff-swarm/cloud-mapping.md`. Verify current names.

## Production checklist

Use the [Production Readiness Checklist](/production-readiness-checklist/).

## Next week

Continue to [w18 Blackboard](/blog/w18-blackboard/).

## Further reading

- OpenAI Agents SDK handoff patterns
- Human agent transfer payloads in contact center APIs

## Disclaimer

Views and examples are my own, for learning purposes, and do not represent my employer.
