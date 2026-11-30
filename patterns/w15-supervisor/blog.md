---
title: "Supervisor pattern: enterprise agentic architecture"
description: "A supervisor routes work to specialist workers with narrow prompts and tools."
pubDate: 2027-02-06
patternWeek: w15
level: Practitioner
acmeStage: w15
readMinutes: 16
---

Q2 begins: one generalist prompt cannot serve warranty, billing, and logistics. A supervisor routes each ticket to a specialist worker with narrow tools.

Priya and Marcus are not chasing novelty — they are sequencing patterns so each week's failure mode is visible before the next permission is granted. That discipline is why the mock tests stay small and the ADR is written before the blog.

## TLDR

- **Supervisor pattern** — A supervisor routes work to specialist workers with narrow prompts and tools.
- Introduce a supervisor that delegates policy vs logistics sub-agents.
- Acme: Acme supervisor sends warranty questions to PolicyWorker and shipping to LogisticsWorker.
- Top failure mode: Supervisor does the work itself — no specialization benefit.
- **Next:** [w16 Hierarchical teams](/blog/w16-hierarchical-teams/)

## What you will learn

- When **Supervisor pattern** beats simpler patterns on the Acme desk.
- How this week extends the storyline in `projects/acme-support/`.
- Cloud mapping focus: Multi-agent runtime.

## Concepts

| Term | Plain explanation | Why it matters |
|------|-------------------|----------------|
| **Pattern** | Supervisor pattern | Names the control-flow shape for this week |
| **Acme stage** | Acme supervisor sends warranty questions to PolicyWorker and shipping to LogisticsWorker. | Runnable narrative increment |
| **Grounding** | Corpus + official docs | Avoid invented vendor facts |

## Prerequisites

Builds on [w14 Q1 retrospective](/blog/w14-q1-retrospective/). See [story bible](https://github.com/shiva171289/agentic-ai-architecture/blob/main/projects/acme-support/docs/story-bible.md) for cast and arc.

## Context

**Acme Manufacturing** sells Widget Pro and spare parts direct to consumers. Priya Sharma runs support; Marcus Chen owns the agent platform. Synthetic data lives in `data/policies.json` and `data/orders.json`.

v1 single agent path; Q2 needs specialists.

The architecture question for w15: Introduce a supervisor that delegates policy vs logistics sub-agents.

## Pattern

A supervisor routes work to specialist workers with narrow prompts and tools.

Introduce a supervisor that delegates policy vs logistics sub-agents. Instrument latency, cost per step, and structured traces before widening tool permissions.

## Architecture

See `diagram.mmd` in this pattern folder and the rendered SVG on the lesson page.

**Logical walkthrough**

1. Request enters the channel with customer and product context.
2. The **Supervisor pattern** shape applies: A supervisor routes work to specialist workers with narrow prompts and tools.
3. Tools and external calls run under least privilege; writes stay gated.
4. The reply includes attributable steps so offline eval can blame the right box.

**Failure path:** Supervisor does the work itself — no specialization benefit.

## Scenario ladder

| Variant | Need | This week | Ships |
|---------|------|-----------|-------|
| Prior patterns | Baseline control flow | No — see earlier weeks | through w14 |
| **This pattern** | Acme supervisor sends warranty questions to PolicyWorker and shipping to… | **Yes** | w15 |
| Later hardening | Production guardrails | No | w28+ |

## When not to use

Skip when compliance demands a fully deterministic workflow with zero generative variation, when observability cannot attribute failures to a step, or when supervisor does the work itself.

## Try it

`projects/acme-support/core/supervisor.py` routes to `PolicyWorker` and `LogisticsWorker`.

```bash
cd projects/acme-support && uv sync --extra dev && uv run pytest
```

Pattern sample:

```bash
cd patterns/w15-supervisor/code && uv sync --extra dev && uv run pytest
```

Follow [STAGES.md](https://github.com/shiva171289/agentic-ai-architecture/blob/main/projects/acme-support/STAGES.md) and `git checkout stage-w15` after tags publish.

## Architect's notebook

| Field | Notes |
|-------|--------|
| Decision | Introduce a supervisor that delegates policy vs logistics sub-agents. |
| Rejected alternative | Defaulting to a bigger agent before measuring this pattern |
| Top failure mode | Supervisor does the work itself — no specialization benefit. |
| Cost hint | Order of $1–5 per 1k mock runs; measure per-step in staging |
| NFRs | Traceability, least-privilege tools, rollback |

## Reference implementation

- Pattern: `patterns/w15-supervisor/code/`
- ADR: `patterns/w15-supervisor/adr.md`
- Acme spine: `projects/acme-support/`

## AWS mapping

Supervisor agent on AgentCore delegates to specialist Lambdas / child agents. See `patterns/w15-supervisor/cloud-mapping.md`. Verify current names.

## Azure mapping

Foundry supervisor routing to worker agents with narrow tool sets. See `patterns/w15-supervisor/cloud-mapping.md`. Verify current names.

## Production checklist

Use the [Production Readiness Checklist](/production-readiness-checklist/).

## Next week

Continue to [w16 Hierarchical teams](/blog/w16-hierarchical-teams/).

## Further reading

- OpenAI multi-agent supervisor pattern cookbooks
- LangGraph supervisor node examples
- VMAO verifier at orchestration level

## Disclaimer

Views and examples are my own, for learning purposes, and do not represent my employer.
