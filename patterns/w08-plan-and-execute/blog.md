---
title: "Plan-and-execute: enterprise agentic architecture"
description: "The planner writes an ordered checklist once; the executor runs each step with fixed tools."
pubDate: 2026-12-19
patternWeek: w08
level: Foundation
acmeStage: w08
readMinutes: 16
---

Jordan Lee’s Widget Pro motor failed on day 89 — still inside the 90-day warranty Priya published last quarter. Marcus cannot let the agent improvise: finance needs an auditable sequence (warranty → stock → ship) before any write tool runs.

Priya and Marcus are not chasing novelty — they are sequencing patterns so each week's failure mode is visible before the next permission is granted. That discipline is why the mock tests stay small and the ADR is written before the blog.

## TLDR

- **Plan-and-execute** — The planner writes an ordered checklist once; the executor runs each step with fixed tools.
- Separate plan generation from execution so humans can approve plans before side effects.
- Acme: Acme plans a replacement-parts flow: verify warranty → check inventory → create shipment.
- Top failure mode: Plan drift — the executor invents steps not in the approved plan.
- **Next:** [w09 Agent or workflow? (decision framework)](/blog/w09-agent-or-workflow/)

## What you will learn

- When **Plan-and-execute** beats simpler patterns on the Acme desk.
- How this week extends the storyline in `projects/acme-support/`.
- Cloud mapping focus: Long-running planners.

## Concepts

| Term | Plain explanation | Why it matters |
|------|-------------------|----------------|
| **Pattern** | Plan-and-execute | Names the control-flow shape for this week |
| **Acme stage** | Acme plans a replacement-parts flow: verify warranty → check inventory → create shipment. | Runnable narrative increment |
| **Grounding** | Corpus + official docs | Avoid invented vendor facts |

## Prerequisites

Builds on [w07 ReAct](/blog/w07-react/). See [story bible](https://github.com/shiva171289/agentic-ai-architecture/blob/main/projects/acme-support/docs/story-bible.md) for cast and arc.

## Context

**Acme Manufacturing** sells Widget Pro and spare parts direct to consumers. Priya Sharma runs support; Marcus Chen owns the agent platform. Synthetic data lives in `data/policies.json` and `data/orders.json`.

w07 ReAct lets the model choose tools at runtime; side-effect flows need an approved plan first.

The architecture question for w08: Separate plan generation from execution so humans can approve plans before side effects.

## Pattern

The planner writes an ordered checklist once; the executor runs each step with fixed tools.

Separate plan generation from execution so humans can approve plans before side effects. Instrument latency, cost per step, and structured traces before widening tool permissions.

## Architecture

See `diagram.mmd` in this pattern folder and the rendered SVG on the lesson page.

**Logical walkthrough**

1. Request enters the channel with customer and product context.
2. The **Plan-and-execute** shape applies: The planner writes an ordered checklist once; the executor runs each step with fixed tools.
3. Tools and external calls run under least privilege; writes stay gated.
4. The reply includes attributable steps so offline eval can blame the right box.

**Failure path:** Plan drift — the executor invents steps not in the approved plan.

## Scenario ladder

| Variant | Need | This week | Ships |
|---------|------|-----------|-------|
| Prior patterns | Baseline control flow | No — see earlier weeks | through w07 |
| **This pattern** | Acme plans a replacement-parts flow: verify warranty → check inventory → create… | **Yes** | w08 |
| Later hardening | Production guardrails | No | w28+ |

## When not to use

Skip when compliance demands a fully deterministic workflow with zero generative variation, when observability cannot attribute failures to a step, or when plan drift.

## Try it

Adds `projects/acme-support/core/plan_execute.py`: `replacement_parts_plan()`, `approve_plan()`, and `execute_plan()` with drift detection when a step is not on the checklist.

```bash
cd projects/acme-support && uv sync --extra dev && uv run pytest
```

Pattern sample:

```bash
cd patterns/w08-plan-and-execute/code && uv sync --extra dev && uv run pytest
```

Follow [STAGES.md](https://github.com/shiva171289/agentic-ai-architecture/blob/main/projects/acme-support/STAGES.md) and `git checkout stage-w08` after tags publish.

## Architect's notebook

| Field | Notes |
|-------|--------|
| Decision | Separate plan generation from execution so humans can approve plans before side effects. |
| Rejected alternative | Defaulting to a bigger agent before measuring this pattern |
| Top failure mode | Plan drift — the executor invents steps not in the approved plan. |
| Cost hint | Order of $1–5 per 1k mock runs; measure per-step in staging |
| NFRs | Traceability, least-privilege tools, rollback |

## Reference implementation

- Pattern: `patterns/w08-plan-and-execute/code/`
- ADR: `patterns/w08-plan-and-execute/adr.md`
- Acme spine: `projects/acme-support/`

## AWS mapping

Bedrock AgentCore or Agents Classic orchestration with Step Functions for fixed post-plan steps; store approved plan in DynamoDB before tool Lambdas run. See `patterns/w08-plan-and-execute/cloud-mapping.md`. Verify current names.

## Azure mapping

Foundry Agent Service plus Durable Functions orchestrator; plan artifact in orchestrator state; Activity Functions execute each checklist step. See `patterns/w08-plan-and-execute/cloud-mapping.md`. Verify current names.

## Production checklist

Use the [Production Readiness Checklist](/production-readiness-checklist/).

## Next week

Continue to [w09 Agent or workflow? (decision framework)](/blog/w09-agent-or-workflow/).

## Further reading

- Anthropic Building effective agents — plan in code where steps are fixed
- LangGraph plan-and-execute tutorials — verify current docs
- LLMCompiler / plan-and-execute survey papers — plan drift mitigation

## Disclaimer

Views and examples are my own, for learning purposes, and do not represent my employer.
