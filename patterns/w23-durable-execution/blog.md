---
title: "Durable execution: enterprise agentic architecture"
description: "Durable execution engines persist orchestration state across process crashes."
pubDate: 2027-04-03
patternWeek: w23
level: Practitioner
acmeStage: w23
readMinutes: 16
---

Lambda recycled mid-saga. In-memory cursors duplicated a charge on replay.

Priya and Marcus are not chasing novelty — they are sequencing patterns so each week's failure mode is visible before the next permission is granted. That discipline is why the mock tests stay small and the ADR is written before the blog.

## TLDR

- **Durable execution** — Durable execution engines persist orchestration state across process crashes.
- Checkpoint saga steps in the orchestrator, not only in agent memory.
- Acme: Acme stores saga cursor in durable store between Lambda invocations.
- Top failure mode: In-memory only state — replay from step one duplicates charges.
- **Next:** [w24 Human-in-the-loop](/blog/w24-human-in-the-loop/)

## What you will learn

- When **Durable execution** beats simpler patterns on the Acme desk.
- How this week extends the storyline in `projects/acme-support/`.
- Cloud mapping focus: Checkpoints / Durable Functions.

## Concepts

| Term | Plain explanation | Why it matters |
|------|-------------------|----------------|
| **Pattern** | Durable execution | Names the control-flow shape for this week |
| **Acme stage** | Acme stores saga cursor in durable store between Lambda invocations. | Runnable narrative increment |
| **Grounding** | Corpus + official docs | Avoid invented vendor facts |

## Prerequisites

Builds on [w22 Saga compensation](/blog/w22-saga-compensation/). See [story bible](https://github.com/shiva171289/agentic-ai-architecture/blob/main/projects/acme-support/docs/story-bible.md) for cast and arc.

## Context

**Acme Manufacturing** sells Widget Pro and spare parts direct to consumers. Priya Sharma runs support; Marcus Chen owns the agent platform. Synthetic data lives in `data/policies.json` and `data/orders.json`.

w22 sagas need cursor persisted across crashes.

The architecture question for w23: Checkpoint saga steps in the orchestrator, not only in agent memory.

## Pattern

Durable execution engines persist orchestration state across process crashes.

Checkpoint saga steps in the orchestrator, not only in agent memory. Instrument latency, cost per step, and structured traces before widening tool permissions.

## Architecture

See `diagram.mmd` in this pattern folder and the rendered SVG on the lesson page.

**Logical walkthrough**

1. Request enters the channel with customer and product context.
2. The **Durable execution** shape applies: Durable execution engines persist orchestration state across process crashes.
3. Tools and external calls run under least privilege; writes stay gated.
4. The reply includes attributable steps so offline eval can blame the right box.

**Failure path:** In-memory only state — replay from step one duplicates charges.

## Scenario ladder

| Variant | Need | This week | Ships |
|---------|------|-----------|-------|
| Prior patterns | Baseline control flow | No — see earlier weeks | through w22 |
| **This pattern** | Acme stores saga cursor in durable store between Lambda invocations. | **Yes** | w23 |
| Later hardening | Production guardrails | No | w28+ |

## When not to use

Skip when compliance demands a fully deterministic workflow with zero generative variation, when observability cannot attribute failures to a step, or when in-memory only state.

## Try it

`projects/acme-support/core/durable.py` persists saga cursor between invocations.

```bash
cd projects/acme-support && uv sync --extra dev && uv run pytest
```

Pattern sample:

```bash
cd patterns/w23-durable-execution/code && uv sync --extra dev && uv run pytest
```

Follow [STAGES.md](https://github.com/shiva171289/agentic-ai-architecture/blob/main/projects/acme-support/STAGES.md) and `git checkout stage-w23` after tags publish.

## Architect's notebook

| Field | Notes |
|-------|--------|
| Decision | Checkpoint saga steps in the orchestrator, not only in agent memory. |
| Rejected alternative | Defaulting to a bigger agent before measuring this pattern |
| Top failure mode | In-memory only state — replay from step one duplicates charges. |
| Cost hint | Order of $1–5 per 1k mock runs; measure per-step in staging |
| NFRs | Traceability, least-privilege tools, rollback |

## Reference implementation

- Pattern: `patterns/w23-durable-execution/code/`
- ADR: `patterns/w23-durable-execution/adr.md`
- Acme spine: `projects/acme-support/`

## AWS mapping

Step Functions execution history as source of truth; no in-memory cursor. See `patterns/w23-durable-execution/cloud-mapping.md`. Verify current names.

## Azure mapping

Durable Functions orchestration state in storage account. See `patterns/w23-durable-execution/cloud-mapping.md`. Verify current names.

## Production checklist

Use the [Production Readiness Checklist](/production-readiness-checklist/).

## Next week

Continue to [w24 Human-in-the-loop](/blog/w24-human-in-the-loop/).

## Further reading

- Durable Functions deterministic replay
- Temporal / Step Functions comparison — verify current

## Disclaimer

Views and examples are my own, for learning purposes, and do not represent my employer.
