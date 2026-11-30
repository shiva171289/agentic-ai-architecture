---
title: "Q1 retrospective + design challenge: enterprise agentic architecture"
description: "Quarter retros inspect Acme v1: what shipped, what broke in mock drills, and the 10× returns challenge."
pubDate: 2027-01-30
patternWeek: w14
level: Foundation
acmeStage: w14
readMinutes: 16
---

Priya runs a tabletop: what if returns 10× next season? Marcus exports golden-set stats and publishes the design challenge answer.

Priya and Marcus are not chasing novelty — they are sequencing patterns so each week's failure mode is visible before the next permission is granted. That discipline is why the mock tests stay small and the ADR is written before the blog.

## TLDR

- **Q1 retrospective + design challenge** — Quarter retros inspect Acme v1: what shipped, what broke in mock drills, and the 10× returns challenge.
- Freeze v1 patterns and publish a design challenge before multi-agent work.
- Acme: Acme simulates 10× return volume and documents bottlenecks for v2.
- Top failure mode: Skipping measurement — you cannot prioritize v2 without v1 golden sets.
- **Next:** [w15 Supervisor pattern](/blog/w15-supervisor/)

## What you will learn

- When **Q1 retrospective + design challenge** beats simpler patterns on the Acme desk.
- How this week extends the storyline in `projects/acme-support/`.
- Cloud mapping focus: Quarter round-up.

## Concepts

| Term | Plain explanation | Why it matters |
|------|-------------------|----------------|
| **Pattern** | Q1 retrospective + design challenge | Names the control-flow shape for this week |
| **Acme stage** | Acme simulates 10× return volume and documents bottlenecks for v2. | Runnable narrative increment |
| **Grounding** | Corpus + official docs | Avoid invented vendor facts |

## Prerequisites

Builds on [w13 Memory](/blog/w13-memory-context/). See [story bible](https://github.com/shiva171289/agentic-ai-architecture/blob/main/projects/acme-support/docs/story-bible.md) for cast and arc.

## Context

**Acme Manufacturing** sells Widget Pro and spare parts direct to consumers. Priya Sharma runs support; Marcus Chen owns the agent platform. Synthetic data lives in `data/policies.json` and `data/orders.json`.

w01–w13 complete Acme v1; measure before multi-agent expansion.

The architecture question for w14: Freeze v1 patterns and publish a design challenge before multi-agent work.

## Pattern

Quarter retros inspect Acme v1: what shipped, what broke in mock drills, and the 10× returns challenge.

Freeze v1 patterns and publish a design challenge before multi-agent work. Instrument latency, cost per step, and structured traces before widening tool permissions.

## Architecture

See `diagram.mmd` in this pattern folder and the rendered SVG on the lesson page.

**Logical walkthrough**

1. Request enters the channel with customer and product context.
2. The **Q1 retrospective + design challenge** shape applies: Quarter retros inspect Acme v1: what shipped, what broke in mock drills, and the 10× returns challenge.
3. Tools and external calls run under least privilege; writes stay gated.
4. The reply includes attributable steps so offline eval can blame the right box.

**Failure path:** Skipping measurement — you cannot prioritize v2 without v1 golden sets.

## Scenario ladder

| Variant | Need | This week | Ships |
|---------|------|-----------|-------|
| Prior patterns | Baseline control flow | No — see earlier weeks | through w13 |
| **This pattern** | Acme simulates 10× return volume and documents bottlenecks for v2. | **Yes** | w14 |
| Later hardening | Production guardrails | No | w28+ |

## When not to use

Skip when compliance demands a fully deterministic workflow with zero generative variation, when observability cannot attribute failures to a step, or when skipping measurement.

## Try it

`projects/acme-support/docs/challenges/q1-10x-returns.md` and `core/quarter_metrics.py` summarizing mock drill results.

```bash
cd projects/acme-support && uv sync --extra dev && uv run pytest
```

Pattern sample:

```bash
cd patterns/w14-q1-retrospective/code && uv sync --extra dev && uv run pytest
```

Follow [STAGES.md](https://github.com/shiva171289/agentic-ai-architecture/blob/main/projects/acme-support/STAGES.md) and `git checkout stage-w14` after tags publish.

## Architect's notebook

| Field | Notes |
|-------|--------|
| Decision | Freeze v1 patterns and publish a design challenge before multi-agent work. |
| Rejected alternative | Defaulting to a bigger agent before measuring this pattern |
| Top failure mode | Skipping measurement — you cannot prioritize v2 without v1 golden sets. |
| Cost hint | Order of $1–5 per 1k mock runs; measure per-step in staging |
| NFRs | Traceability, least-privilege tools, rollback |

## Reference implementation

- Pattern: `patterns/w14-q1-retrospective/code/`
- ADR: `patterns/w14-q1-retrospective/adr.md`
- Acme spine: `projects/acme-support/`

## AWS mapping

Export mock drill metrics from CloudWatch custom metrics dashboard. See `patterns/w14-q1-retrospective/cloud-mapping.md`. Verify current names.

## Azure mapping

Application Insights queries for v1 latency/cost baselines. See `patterns/w14-q1-retrospective/cloud-mapping.md`. Verify current names.

## Production checklist

Use the [Production Readiness Checklist](/production-readiness-checklist/).

## Next week

Continue to [w15 Supervisor pattern](/blog/w15-supervisor/).

## Further reading

- Golden set eval basics — offline accuracy before v2
- Design challenge facilitation — architecture review formats

## Disclaimer

Views and examples are my own, for learning purposes, and do not represent my employer.
