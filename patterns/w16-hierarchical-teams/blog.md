---
title: "Hierarchical teams: enterprise agentic architecture"
description: "Nested teams mirror org charts: lead agent, domain agents, and shared escalation paths."
pubDate: 2027-02-13
patternWeek: w16
level: Practitioner
acmeStage: w16
readMinutes: 16
---

Warranty disputes need a lead agent plus evidence gatherers. Marcus nests a `WarrantyDispute` team under the supervisor with one escalation ID.

Priya and Marcus are not chasing novelty — they are sequencing patterns so each week's failure mode is visible before the next permission is granted. That discipline is why the mock tests stay small and the ADR is written before the blog.

## TLDR

- **Hierarchical teams** — Nested teams mirror org charts: lead agent, domain agents, and shared escalation paths.
- Model warranty disputes as a sub-team under the support supervisor.
- Acme: Acme nests WarrantyDispute under Supervisor with a single escalation ID.
- Top failure mode: Circular handoffs between peers without a lead.
- **Next:** [w17 Handoff & swarm](/blog/w17-handoff-swarm/)

## What you will learn

- When **Hierarchical teams** beats simpler patterns on the Acme desk.
- How this week extends the storyline in `projects/acme-support/`.
- Cloud mapping focus: Nested orchestration.

## Concepts

| Term | Plain explanation | Why it matters |
|------|-------------------|----------------|
| **Pattern** | Hierarchical teams | Names the control-flow shape for this week |
| **Acme stage** | Acme nests WarrantyDispute under Supervisor with a single escalation ID. | Runnable narrative increment |
| **Grounding** | Corpus + official docs | Avoid invented vendor facts |

## Prerequisites

Builds on [w15 Supervisor](/blog/w15-supervisor/). See [story bible](https://github.com/shiva171289/agentic-ai-architecture/blob/main/projects/acme-support/docs/story-bible.md) for cast and arc.

## Context

**Acme Manufacturing** sells Widget Pro and spare parts direct to consumers. Priya Sharma runs support; Marcus Chen owns the agent platform. Synthetic data lives in `data/policies.json` and `data/orders.json`.

w15 flat supervisor; disputes need nested team.

The architecture question for w16: Model warranty disputes as a sub-team under the support supervisor.

## Pattern

Nested teams mirror org charts: lead agent, domain agents, and shared escalation paths.

Model warranty disputes as a sub-team under the support supervisor. Instrument latency, cost per step, and structured traces before widening tool permissions.

## Architecture

See `diagram.mmd` in this pattern folder and the rendered SVG on the lesson page.

**Logical walkthrough**

1. Request enters the channel with customer and product context.
2. The **Hierarchical teams** shape applies: Nested teams mirror org charts: lead agent, domain agents, and shared escalation paths.
3. Tools and external calls run under least privilege; writes stay gated.
4. The reply includes attributable steps so offline eval can blame the right box.

**Failure path:** Circular handoffs between peers without a lead.

## Scenario ladder

| Variant | Need | This week | Ships |
|---------|------|-----------|-------|
| Prior patterns | Baseline control flow | No — see earlier weeks | through w15 |
| **This pattern** | Acme nests WarrantyDispute under Supervisor with a single escalation ID. | **Yes** | w16 |
| Later hardening | Production guardrails | No | w28+ |

## When not to use

Skip when compliance demands a fully deterministic workflow with zero generative variation, when observability cannot attribute failures to a step, or when circular handoffs between peers without a lead..

## Try it

Extends `supervisor.py` with hierarchical delegation to dispute sub-team.

```bash
cd projects/acme-support && uv sync --extra dev && uv run pytest
```

Pattern sample:

```bash
cd patterns/w16-hierarchical-teams/code && uv sync --extra dev && uv run pytest
```

Follow [STAGES.md](https://github.com/shiva171289/agentic-ai-architecture/blob/main/projects/acme-support/STAGES.md) and `git checkout stage-w16` after tags publish.

## Architect's notebook

| Field | Notes |
|-------|--------|
| Decision | Model warranty disputes as a sub-team under the support supervisor. |
| Rejected alternative | Defaulting to a bigger agent before measuring this pattern |
| Top failure mode | Circular handoffs between peers without a lead. |
| Cost hint | Order of $1–5 per 1k mock runs; measure per-step in staging |
| NFRs | Traceability, least-privilege tools, rollback |

## Reference implementation

- Pattern: `patterns/w16-hierarchical-teams/code/`
- ADR: `patterns/w16-hierarchical-teams/adr.md`
- Acme spine: `projects/acme-support/`

## AWS mapping

Parent agent spawns child runtime sessions with scoped credentials. See `patterns/w16-hierarchical-teams/cloud-mapping.md`. Verify current names.

## Azure mapping

Nested Durable orchestrations or child Foundry agents under team lead. See `patterns/w16-hierarchical-teams/cloud-mapping.md`. Verify current names.

## Production checklist

Use the [Production Readiness Checklist](/production-readiness-checklist/).

## Next week

Continue to [w17 Handoff & swarm](/blog/w17-handoff-swarm/).

## Further reading

- CrewAI hierarchical process — lead delegates to roles
- Microsoft multi-agent nested orchestration docs

## Disclaimer

Views and examples are my own, for learning purposes, and do not represent my employer.
