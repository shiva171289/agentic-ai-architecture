---
title: "Tool calling: enterprise agentic architecture"
description: "Tool calling is the contract layer: typed names, JSON schema, and a pre-execution check."
pubDate: 2027-01-02
patternWeek: w10
level: Foundation
acmeStage: w10
readMinutes: 16
---

The model keeps inventing `refund_order` parameters. Marcus formalizes **one** read tool with JSON schema validation before execution — extending the w07 allowlist into typed contracts.

Priya and Marcus are not chasing novelty — they are sequencing patterns so each week's failure mode is visible before the next permission is granted. That discipline is why the mock tests stay small and the ADR is written before the blog.

## TLDR

- **Tool calling** — Tool calling is the contract layer: typed names, JSON schema, and a pre-execution check.
- Expose `get_order_status` as the first write-free tool with strict schema validation.
- Acme: Acme wires read-only order lookup with explicit allowlist and argument validation.
- Top failure mode: Model invents parameters — blocked only if schema check is enforced in code.
- **Next:** [w11 MCP servers](/blog/w11-mcp-servers/)

## What you will learn

- When **Tool calling** beats simpler patterns on the Acme desk.
- How this week extends the storyline in `projects/acme-support/`.
- Cloud mapping focus: Lambda vs Functions.

## Concepts

| Term | Plain explanation | Why it matters |
|------|-------------------|----------------|
| **Pattern** | Tool calling | Names the control-flow shape for this week |
| **Acme stage** | Acme wires read-only order lookup with explicit allowlist and argument validation. | Runnable narrative increment |
| **Grounding** | Corpus + official docs | Avoid invented vendor facts |

## Prerequisites

Builds on [w09 Agent or workflow](/blog/w09-agent-or-workflow/). See [story bible](https://github.com/shiva171289/agentic-ai-architecture/blob/main/projects/acme-support/docs/story-bible.md) for cast and arc.

## Context

**Acme Manufacturing** sells Widget Pro and spare parts direct to consumers. Priya Sharma runs support; Marcus Chen owns the agent platform. Synthetic data lives in `data/policies.json` and `data/orders.json`.

w07–w09 defined when agents run; this week hardens the tool contract.

The architecture question for w10: Expose `get_order_status` as the first write-free tool with strict schema validation.

## Pattern

Tool calling is the contract layer: typed names, JSON schema, and a pre-execution check.

Expose `get_order_status` as the first write-free tool with strict schema validation. Instrument latency, cost per step, and structured traces before widening tool permissions.

## Architecture

See `diagram.mmd` in this pattern folder and the rendered SVG on the lesson page.

**Logical walkthrough**

1. Request enters the channel with customer and product context.
2. The **Tool calling** shape applies: Tool calling is the contract layer: typed names, JSON schema, and a pre-execution check.
3. Tools and external calls run under least privilege; writes stay gated.
4. The reply includes attributable steps so offline eval can blame the right box.

**Failure path:** Model invents parameters — blocked only if schema check is enforced in code.

## Scenario ladder

| Variant | Need | This week | Ships |
|---------|------|-----------|-------|
| Prior patterns | Baseline control flow | No — see earlier weeks | through w09 |
| **This pattern** | Acme wires read-only order lookup with explicit allowlist and argument… | **Yes** | w10 |
| Later hardening | Production guardrails | No | w28+ |

## When not to use

Skip when compliance demands a fully deterministic workflow with zero generative variation, when observability cannot attribute failures to a step, or when model invents parameters.

## Try it

`projects/acme-support/core/tools_registry.py` exposes `get_order_status` with schema check used by ReAct and future MCP.

```bash
cd projects/acme-support && uv sync --extra dev && uv run pytest
```

Pattern sample:

```bash
cd patterns/w10-tool-calling/code && uv sync --extra dev && uv run pytest
```

Follow [STAGES.md](https://github.com/shiva171289/agentic-ai-architecture/blob/main/projects/acme-support/STAGES.md) and `git checkout stage-w10` after tags publish.

## Architect's notebook

| Field | Notes |
|-------|--------|
| Decision | Expose `get_order_status` as the first write-free tool with strict schema validation. |
| Rejected alternative | Defaulting to a bigger agent before measuring this pattern |
| Top failure mode | Model invents parameters — blocked only if schema check is enforced in code. |
| Cost hint | Order of $1–5 per 1k mock runs; measure per-step in staging |
| NFRs | Traceability, least-privilege tools, rollback |

## Reference implementation

- Pattern: `patterns/w10-tool-calling/code/`
- ADR: `patterns/w10-tool-calling/adr.md`
- Acme spine: `projects/acme-support/`

## AWS mapping

Bedrock tool_use blocks → Lambda with JSON schema validation; IAM scoped read on order table. See `patterns/w10-tool-calling/cloud-mapping.md`. Verify current names.

## Azure mapping

Foundry function-call blocks → Azure Functions with Pydantic validation; managed identity read. See `patterns/w10-tool-calling/cloud-mapping.md`. Verify current names.

## Production checklist

Use the [Production Readiness Checklist](/production-readiness-checklist/).

## Next week

Continue to [w11 MCP servers](/blog/w11-mcp-servers/).

## Further reading

- OpenAI function calling / tool use schema docs
- Gorilla — API hallucination risk
- Bedrock Converse API toolConfig — verify parameter

## Disclaimer

Views and examples are my own, for learning purposes, and do not represent my employer.
