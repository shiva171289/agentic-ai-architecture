---
title: "Multi-agent reference architecture: enterprise agentic architecture"
description: "v2 reference architecture maps supervisors, buses, memory, MCP, and observability."
pubDate: 2027-04-24
patternWeek: w26
level: Practitioner
acmeStage: w26
readMinutes: 16
---

Marcus publishes the end-to-end Acme v2 map — supervisors, bus, memory, MCP, observability — before production-hardening weeks. **v2** releases here.

Priya and Marcus are not chasing novelty — they are sequencing patterns so each week's failure mode is visible before the next permission is granted. That discipline is why the mock tests stay small and the ADR is written before the blog.

## TLDR

- **Multi-agent reference architecture** — v2 reference architecture maps supervisors, buses, memory, MCP, and observability.
- Publish end-to-end map for Acme v2 before production-hardening weeks.
- Acme: Acme documents the full multi-agent support map and pins v2 tag.
- Top failure mode: Diagram without ownership — no team maintains each box.
- **Next:** [course map](/course/)

## What you will learn

- When **Multi-agent reference architecture** beats simpler patterns on the Acme desk.
- How this week extends the storyline in `projects/acme-support/`.
- Cloud mapping focus: End-to-end map.

## Concepts

| Term | Plain explanation | Why it matters |
|------|-------------------|----------------|
| **Pattern** | Multi-agent reference architecture | Names the control-flow shape for this week |
| **Acme stage** | Acme documents the full multi-agent support map and pins v2 tag. | Runnable narrative increment |
| **Grounding** | Corpus + official docs | Avoid invented vendor facts |

## Prerequisites

Builds on [w25 KG-RAG](/blog/w25-kg-rag/). See [story bible](https://github.com/shiva171289/agentic-ai-architecture/blob/main/projects/acme-support/docs/story-bible.md) for cast and arc.

## Context

**Acme Manufacturing** sells Widget Pro and spare parts direct to consumers. Priya Sharma runs support; Marcus Chen owns the agent platform. Synthetic data lives in `data/policies.json` and `data/orders.json`.

w15–w25 introduced supervisors, bus, memory, MCP, sagas.

The architecture question for w26: Publish end-to-end map for Acme v2 before production-hardening weeks.

## Pattern

v2 reference architecture maps supervisors, buses, memory, MCP, and observability.

Publish end-to-end map for Acme v2 before production-hardening weeks. Instrument latency, cost per step, and structured traces before widening tool permissions.

## Architecture

See `diagram.mmd` in this pattern folder and the rendered SVG on the lesson page.

**Logical walkthrough**

1. Request enters the channel with customer and product context.
2. The **Multi-agent reference architecture** shape applies: v2 reference architecture maps supervisors, buses, memory, MCP, and observability.
3. Tools and external calls run under least privilege; writes stay gated.
4. The reply includes attributable steps so offline eval can blame the right box.

**Failure path:** Diagram without ownership — no team maintains each box.

## Scenario ladder

| Variant | Need | This week | Ships |
|---------|------|-----------|-------|
| Prior patterns | Baseline control flow | No — see earlier weeks | through w25 |
| **This pattern** | Acme documents the full multi-agent support map and pins v2 tag. | **Yes** | w26 |
| Later hardening | Production guardrails | No | w28+ |

## When not to use

Skip when compliance demands a fully deterministic workflow with zero generative variation, when observability cannot attribute failures to a step, or when diagram without ownership.

## Try it

`projects/acme-support/docs/v2-reference.md` and `core/platform.py` integration smoke.

```bash
cd projects/acme-support && uv sync --extra dev && uv run pytest
```

Pattern sample:

```bash
cd patterns/w26-multi-agent-reference/code && uv sync --extra dev && uv run pytest
```

Follow [STAGES.md](https://github.com/shiva171289/agentic-ai-architecture/blob/main/projects/acme-support/STAGES.md) and `git checkout stage-w26` after tags publish.

## Architect's notebook

| Field | Notes |
|-------|--------|
| Decision | Publish end-to-end map for Acme v2 before production-hardening weeks. |
| Rejected alternative | Defaulting to a bigger agent before measuring this pattern |
| Top failure mode | Diagram without ownership — no team maintains each box. |
| Cost hint | Order of $1–5 per 1k mock runs; measure per-step in staging |
| NFRs | Traceability, least-privilege tools, rollback |

## Reference implementation

- Pattern: `patterns/w26-multi-agent-reference/code/`
- ADR: `patterns/w26-multi-agent-reference/adr.md`
- Acme spine: `projects/acme-support/`

## AWS mapping

Single reference diagram: ingress, supervisor, MCP gateway, memory, observability. See `patterns/w26-multi-agent-reference/cloud-mapping.md`. Verify current names.

## Azure mapping

Parallel map: APIM, Foundry agents, Service Bus, App Insights. See `patterns/w26-multi-agent-reference/cloud-mapping.md`. Verify current names.

## Production checklist

Use the [Production Readiness Checklist](/production-readiness-checklist/).

## Next week

Continue to [course map](/course/).

## Further reading

- Enterprise agent reference architectures (AWS/Azure well-architected lenses)
- NIST AI RMF for multi-agent ownership

## Disclaimer

Views and examples are my own, for learning purposes, and do not represent my employer.
