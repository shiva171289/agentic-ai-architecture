---
title: "Blackboard: enterprise agentic architecture"
description: "A blackboard is shared mutable state that specialists read and write under locks."
pubDate: 2027-02-27
patternWeek: w18
level: Practitioner
acmeStage: w18
readMinutes: 16
---

Refund case 7041 needs shared evidence: receipts, hypotheses, and status. Specialists read/write a blackboard under append-only rules.

Priya and Marcus are not chasing novelty — they are sequencing patterns so each week's failure mode is visible before the next permission is granted. That discipline is why the mock tests stay small and the ADR is written before the blog.

## TLDR

- **Blackboard** — A blackboard is shared mutable state that specialists read and write under locks.
- Use a refund investigation board storing evidence, hypotheses, and status.
- Acme: Acme blackboard tracks refund case 7041 with append-only evidence log.
- Top failure mode: Race conditions — two agents overwrite conclusions.
- **Next:** [w19 Long-running background agents](/blog/w19-long-running-background-agents/)

## What you will learn

- When **Blackboard** beats simpler patterns on the Acme desk.
- How this week extends the storyline in `projects/acme-support/`.
- Cloud mapping focus: Shared state store.

## Concepts

| Term | Plain explanation | Why it matters |
|------|-------------------|----------------|
| **Pattern** | Blackboard | Names the control-flow shape for this week |
| **Acme stage** | Acme blackboard tracks refund case 7041 with append-only evidence log. | Runnable narrative increment |
| **Grounding** | Corpus + official docs | Avoid invented vendor facts |

## Prerequisites

Builds on [w17 Handoff swarm](/blog/w17-handoff-swarm/). See [story bible](https://github.com/shiva171289/agentic-ai-architecture/blob/main/projects/acme-support/docs/story-bible.md) for cast and arc.

## Context

**Acme Manufacturing** sells Widget Pro and spare parts direct to consumers. Priya Sharma runs support; Marcus Chen owns the agent platform. Synthetic data lives in `data/policies.json` and `data/orders.json`.

Specialists need shared mutable investigation state.

The architecture question for w18: Use a refund investigation board storing evidence, hypotheses, and status.

## Pattern

A blackboard is shared mutable state that specialists read and write under locks.

Use a refund investigation board storing evidence, hypotheses, and status. Instrument latency, cost per step, and structured traces before widening tool permissions.

## Architecture

See `diagram.mmd` in this pattern folder and the rendered SVG on the lesson page.

**Logical walkthrough**

1. Request enters the channel with customer and product context.
2. The **Blackboard** shape applies: A blackboard is shared mutable state that specialists read and write under locks.
3. Tools and external calls run under least privilege; writes stay gated.
4. The reply includes attributable steps so offline eval can blame the right box.

**Failure path:** Race conditions — two agents overwrite conclusions.

## Scenario ladder

| Variant | Need | This week | Ships |
|---------|------|-----------|-------|
| Prior patterns | Baseline control flow | No — see earlier weeks | through w17 |
| **This pattern** | Acme blackboard tracks refund case 7041 with append-only evidence log. | **Yes** | w18 |
| Later hardening | Production guardrails | No | w28+ |

## When not to use

Skip when compliance demands a fully deterministic workflow with zero generative variation, when observability cannot attribute failures to a step, or when race conditions.

## Try it

`projects/acme-support/core/blackboard.py` for refund investigations.

```bash
cd projects/acme-support && uv sync --extra dev && uv run pytest
```

Pattern sample:

```bash
cd patterns/w18-blackboard/code && uv sync --extra dev && uv run pytest
```

Follow [STAGES.md](https://github.com/shiva171289/agentic-ai-architecture/blob/main/projects/acme-support/STAGES.md) and `git checkout stage-w18` after tags publish.

## Architect's notebook

| Field | Notes |
|-------|--------|
| Decision | Use a refund investigation board storing evidence, hypotheses, and status. |
| Rejected alternative | Defaulting to a bigger agent before measuring this pattern |
| Top failure mode | Race conditions — two agents overwrite conclusions. |
| Cost hint | Order of $1–5 per 1k mock runs; measure per-step in staging |
| NFRs | Traceability, least-privilege tools, rollback |

## Reference implementation

- Pattern: `patterns/w18-blackboard/code/`
- ADR: `patterns/w18-blackboard/adr.md`
- Acme spine: `projects/acme-support/`

## AWS mapping

DynamoDB blackboard item per case; conditional writes for append-only evidence. See `patterns/w18-blackboard/cloud-mapping.md`. Verify current names.

## Azure mapping

Cosmos DB document per case with etag concurrency. See `patterns/w18-blackboard/cloud-mapping.md`. Verify current names.

## Production checklist

Use the [Production Readiness Checklist](/production-readiness-checklist/).

## Next week

Continue to [w19 Long-running background agents](/blog/w19-long-running-background-agents/).

## Further reading

- Blackboard architecture (AI classical)
- Shared state in multi-agent refund investigations

## Disclaimer

Views and examples are my own, for learning purposes, and do not represent my employer.
