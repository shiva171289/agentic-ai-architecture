---
title: "MCP servers: enterprise agentic architecture"
description: "MCP turns tools into discoverable servers with manifests instead of hard-coded imports."
pubDate: 2027-01-09
patternWeek: w11
level: Foundation
acmeStage: w11
readMinutes: 16
---

Three teams maintain order, policy, and ticket integrations. Marcus registers them as discoverable MCP-style servers instead of hard-coded imports.

Priya and Marcus are not chasing novelty — they are sequencing patterns so each week's failure mode is visible before the next permission is granted. That discipline is why the mock tests stay small and the ADR is written before the blog.

## TLDR

- **MCP servers** — MCP turns tools into discoverable servers with manifests instead of hard-coded imports.
- Register order and CRM capabilities as MCP resources behind a gateway.
- Acme: Acme maintains a small MCP registry: orders (read), policies (read), tickets (write gated).
- Top failure mode: Shadow servers — unreviewed MCP endpoints in production.
- **Next:** [w12 Agentic RAG](/blog/w12-agentic-rag/)

## What you will learn

- When **MCP servers** beats simpler patterns on the Acme desk.
- How this week extends the storyline in `projects/acme-support/`.
- Cloud mapping focus: AgentCore Gateway vs APIM MCP.

## Concepts

| Term | Plain explanation | Why it matters |
|------|-------------------|----------------|
| **Pattern** | MCP servers | Names the control-flow shape for this week |
| **Acme stage** | Acme maintains a small MCP registry: orders (read), policies (read), tickets (write gated). | Runnable narrative increment |
| **Grounding** | Corpus + official docs | Avoid invented vendor facts |

## Prerequisites

Builds on [w10 Tool calling](/blog/w10-tool-calling/). See [story bible](https://github.com/shiva171289/agentic-ai-architecture/blob/main/projects/acme-support/docs/story-bible.md) for cast and arc.

## Context

**Acme Manufacturing** sells Widget Pro and spare parts direct to consumers. Priya Sharma runs support; Marcus Chen owns the agent platform. Synthetic data lives in `data/policies.json` and `data/orders.json`.

w10 registers tools in code; MCP externalizes discovery for multiple teams.

The architecture question for w11: Register order and CRM capabilities as MCP resources behind a gateway.

## Pattern

MCP turns tools into discoverable servers with manifests instead of hard-coded imports.

Register order and CRM capabilities as MCP resources behind a gateway. Instrument latency, cost per step, and structured traces before widening tool permissions.

## Architecture

See `diagram.mmd` in this pattern folder and the rendered SVG on the lesson page.

**Logical walkthrough**

1. Request enters the channel with customer and product context.
2. The **MCP servers** shape applies: MCP turns tools into discoverable servers with manifests instead of hard-coded imports.
3. Tools and external calls run under least privilege; writes stay gated.
4. The reply includes attributable steps so offline eval can blame the right box.

**Failure path:** Shadow servers — unreviewed MCP endpoints in production.

## Scenario ladder

| Variant | Need | This week | Ships |
|---------|------|-----------|-------|
| Prior patterns | Baseline control flow | No — see earlier weeks | through w10 |
| **This pattern** | Acme maintains a small MCP registry: orders (read), policies (read), tickets… | **Yes** | w11 |
| Later hardening | Production guardrails | No | w28+ |

## When not to use

Skip when compliance demands a fully deterministic workflow with zero generative variation, when observability cannot attribute failures to a step, or when shadow servers.

## Try it

`projects/acme-support/core/mcp_registry.py` lists servers, tools, and write gates.

```bash
cd projects/acme-support && uv sync --extra dev && uv run pytest
```

Pattern sample:

```bash
cd patterns/w11-mcp-servers/code && uv sync --extra dev && uv run pytest
```

Follow [STAGES.md](https://github.com/shiva171289/agentic-ai-architecture/blob/main/projects/acme-support/STAGES.md) and `git checkout stage-w11` after tags publish.

## Architect's notebook

| Field | Notes |
|-------|--------|
| Decision | Register order and CRM capabilities as MCP resources behind a gateway. |
| Rejected alternative | Defaulting to a bigger agent before measuring this pattern |
| Top failure mode | Shadow servers — unreviewed MCP endpoints in production. |
| Cost hint | Order of $1–5 per 1k mock runs; measure per-step in staging |
| NFRs | Traceability, least-privilege tools, rollback |

## Reference implementation

- Pattern: `patterns/w11-mcp-servers/code/`
- ADR: `patterns/w11-mcp-servers/adr.md`
- Acme spine: `projects/acme-support/`

## AWS mapping

AgentCore Gateway exposes reviewed MCP servers; private registry in code matches production allowlist. See `patterns/w11-mcp-servers/cloud-mapping.md`. Verify current names.

## Azure mapping

Azure API Management MCP endpoint or Foundry Toolbox grouping tools behind one MCP URL. See `patterns/w11-mcp-servers/cloud-mapping.md`. Verify current names.

## Production checklist

Use the [Production Readiness Checklist](/production-readiness-checklist/).

## Next week

Continue to [w12 Agentic RAG](/blog/w12-agentic-rag/).

## Further reading

- Model Context Protocol specification — modelcontextprotocol.io
- Anthropic MCP announcement and security guidance
- AWS AgentCore Gateway MCP patterns — verify docs

## Disclaimer

Views and examples are my own, for learning purposes, and do not represent my employer.
