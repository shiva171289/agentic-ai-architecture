---
title: "Agent or workflow? (decision framework): enterprise agentic architecture"
description: "Not every ticket needs an agent. Score the request and pick workflow or agent up front."
pubDate: 2026-12-26
patternWeek: w09
level: Foundation
acmeStage: w09
readMinutes: 16
---

Black Friday refunds flooded in. A $47 lookup is not a $2,400 refund with inventory compensation. Priya asks Marcus to document which flows stay deterministic workflows and which earn an agent.

Priya and Marcus are not chasing novelty — they are sequencing patterns so each week's failure mode is visible before the next permission is granted. That discipline is why the mock tests stay small and the ADR is written before the blog.

## TLDR

- **Agent or workflow? (decision framework)** — Not every ticket needs an agent. Score the request and pick workflow or agent up front.
- Document explicit criteria (tool count, branching, human approvals) before defaulting to agents.
- Acme: Acme architects a decision matrix: refunds over $500 need workflow; lookups stay agentic.
- Top failure mode: Agent for a job that is a static checklist — unpredictable cost.
- **Next:** [w10 Tool calling](/blog/w10-tool-calling/)

## What you will learn

- When **Agent or workflow? (decision framework)** beats simpler patterns on the Acme desk.
- How this week extends the storyline in `projects/acme-support/`.
- Cloud mapping focus: Decision criteria.

## Concepts

| Term | Plain explanation | Why it matters |
|------|-------------------|----------------|
| **Pattern** | Agent or workflow? (decision framework) | Names the control-flow shape for this week |
| **Acme stage** | Acme architects a decision matrix: refunds over $500 need workflow; lookups stay agentic. | Runnable narrative increment |
| **Grounding** | Corpus + official docs | Avoid invented vendor facts |

## Prerequisites

Builds on [w08 Plan-and-execute](/blog/w08-plan-and-execute/). See [story bible](https://github.com/shiva171289/agentic-ai-architecture/blob/main/projects/acme-support/docs/story-bible.md) for cast and arc.

## Context

**Acme Manufacturing** sells Widget Pro and spare parts direct to consumers. Priya Sharma runs support; Marcus Chen owns the agent platform. Synthetic data lives in `data/policies.json` and `data/orders.json`.

w08 separates plan from execution; not every ticket needs that flexibility.

The architecture question for w09: Document explicit criteria (tool count, branching, human approvals) before defaulting to agents.

## Pattern

Not every ticket needs an agent. Score the request and pick workflow or agent up front.

Document explicit criteria (tool count, branching, human approvals) before defaulting to agents. Instrument latency, cost per step, and structured traces before widening tool permissions.

## Architecture

See `diagram.mmd` in this pattern folder and the rendered SVG on the lesson page.

**Logical walkthrough**

1. Request enters the channel with customer and product context.
2. The **Agent or workflow? (decision framework)** shape applies: Not every ticket needs an agent. Score the request and pick workflow or agent up front.
3. Tools and external calls run under least privilege; writes stay gated.
4. The reply includes attributable steps so offline eval can blame the right box.

**Failure path:** Agent for a job that is a static checklist — unpredictable cost.

## Scenario ladder

| Variant | Need | This week | Ships |
|---------|------|-----------|-------|
| Prior patterns | Baseline control flow | No — see earlier weeks | through w08 |
| **This pattern** | Acme architects a decision matrix: refunds over $500 need workflow; lookups… | **Yes** | w09 |
| Later hardening | Production guardrails | No | w28+ |

## When not to use

Skip when compliance demands a fully deterministic workflow with zero generative variation, when observability cannot attribute failures to a step, or when agent for a job that is a static checklist.

## Try it

Spine increment is `projects/acme-support/docs/agent-or-workflow-matrix.md` plus pattern sample scoring in `patterns/w09-agent-or-workflow/code/`.

```bash
cd projects/acme-support && uv sync --extra dev && uv run pytest
```

Pattern sample:

```bash
cd patterns/w09-agent-or-workflow/code && uv sync --extra dev && uv run pytest
```

Follow [STAGES.md](https://github.com/shiva171289/agentic-ai-architecture/blob/main/projects/acme-support/STAGES.md) and `git checkout stage-w09` after tags publish.

## Architect's notebook

| Field | Notes |
|-------|--------|
| Decision | Document explicit criteria (tool count, branching, human approvals) before defaulting to agents. |
| Rejected alternative | Defaulting to a bigger agent before measuring this pattern |
| Top failure mode | Agent for a job that is a static checklist — unpredictable cost. |
| Cost hint | Order of $1–5 per 1k mock runs; measure per-step in staging |
| NFRs | Traceability, least-privilege tools, rollback |

## Reference implementation

- Pattern: `patterns/w09-agent-or-workflow/code/`
- ADR: `patterns/w09-agent-or-workflow/adr.md`
- Acme spine: `projects/acme-support/`

## AWS mapping

Decision matrix maps high-value refunds to Step Functions with human tasks; lookups stay on AgentCore runtime. See `patterns/w09-agent-or-workflow/cloud-mapping.md`. Verify current names.

## Azure mapping

Logic Apps / Durable for deterministic refunds; Foundry agents for open-ended threads. See `patterns/w09-agent-or-workflow/cloud-mapping.md`. Verify current names.

## Production checklist

Use the [Production Readiness Checklist](/production-readiness-checklist/).

## Next week

Continue to [w10 Tool calling](/blog/w10-tool-calling/).

## Further reading

- Anthropic — workflows have predefined code paths; agents direct their own process
- AWS prescriptive guidance on when to use Step Functions vs autonomous agents
- Microsoft Learn — choose deterministic workflow vs agentic extension

## Disclaimer

Views and examples are my own, for learning purposes, and do not represent my employer.
