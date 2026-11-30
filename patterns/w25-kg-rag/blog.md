---
title: "Knowledge-graph RAG: enterprise agentic architecture"
description: "Knowledge-graph RAG traverses product–symptom–policy edges before generation."
pubDate: 2027-04-17
patternWeek: w25
level: Practitioner
acmeStage: w25
readMinutes: 16
---

Widget Pro overheating tickets need product → symptom → policy traversal, not keyword luck.

Priya and Marcus are not chasing novelty — they are sequencing patterns so each week's failure mode is visible before the next permission is granted. That discipline is why the mock tests stay small and the ADR is written before the blog.

## TLDR

- **Knowledge-graph RAG** — Knowledge-graph RAG traverses product–symptom–policy edges before generation.
- Query graph for symptom `overheating` → model SKUs → link warranty clause.
- Acme: Acme links Widget Pro symptoms to return policy nodes.
- Top failure mode: Graph stale — correct traversal, wrong policy node.
- **Next:** [w26 Multi-agent reference architecture](/blog/w26-multi-agent-reference/)

## What you will learn

- When **Knowledge-graph RAG** beats simpler patterns on the Acme desk.
- How this week extends the storyline in `projects/acme-support/`.
- Cloud mapping focus: Neptune vs Cosmos DB.

## Concepts

| Term | Plain explanation | Why it matters |
|------|-------------------|----------------|
| **Pattern** | Knowledge-graph RAG | Names the control-flow shape for this week |
| **Acme stage** | Acme links Widget Pro symptoms to return policy nodes. | Runnable narrative increment |
| **Grounding** | Corpus + official docs | Avoid invented vendor facts |

## Prerequisites

Builds on [w24 Human-in-the-loop](/blog/w24-human-in-the-loop/). See [story bible](https://github.com/shiva171289/agentic-ai-architecture/blob/main/projects/acme-support/docs/story-bible.md) for cast and arc.

## Context

**Acme Manufacturing** sells Widget Pro and spare parts direct to consumers. Priya Sharma runs support; Marcus Chen owns the agent platform. Synthetic data lives in `data/policies.json` and `data/orders.json`.

Vector-only RAG missed product–symptom–policy edges.

The architecture question for w25: Query graph for symptom `overheating` → model SKUs → link warranty clause.

## Pattern

Knowledge-graph RAG traverses product–symptom–policy edges before generation.

Query graph for symptom `overheating` → model SKUs → link warranty clause. Instrument latency, cost per step, and structured traces before widening tool permissions.

## Architecture

See `diagram.mmd` in this pattern folder and the rendered SVG on the lesson page.

**Logical walkthrough**

1. Request enters the channel with customer and product context.
2. The **Knowledge-graph RAG** shape applies: Knowledge-graph RAG traverses product–symptom–policy edges before generation.
3. Tools and external calls run under least privilege; writes stay gated.
4. The reply includes attributable steps so offline eval can blame the right box.

**Failure path:** Graph stale — correct traversal, wrong policy node.

## Scenario ladder

| Variant | Need | This week | Ships |
|---------|------|-----------|-------|
| Prior patterns | Baseline control flow | No — see earlier weeks | through w24 |
| **This pattern** | Acme links Widget Pro symptoms to return policy nodes. | **Yes** | w25 |
| Later hardening | Production guardrails | No | w28+ |

## When not to use

Skip when compliance demands a fully deterministic workflow with zero generative variation, when observability cannot attribute failures to a step, or when graph stale.

## Try it

`projects/acme-support/core/kg.py` plus `data/kg_edges.json` fixture graph.

```bash
cd projects/acme-support && uv sync --extra dev && uv run pytest
```

Pattern sample:

```bash
cd patterns/w25-kg-rag/code && uv sync --extra dev && uv run pytest
```

Follow [STAGES.md](https://github.com/shiva171289/agentic-ai-architecture/blob/main/projects/acme-support/STAGES.md) and `git checkout stage-w25` after tags publish.

## Architect's notebook

| Field | Notes |
|-------|--------|
| Decision | Query graph for symptom `overheating` → model SKUs → link warranty clause. |
| Rejected alternative | Defaulting to a bigger agent before measuring this pattern |
| Top failure mode | Graph stale — correct traversal, wrong policy node. |
| Cost hint | Order of $1–5 per 1k mock runs; measure per-step in staging |
| NFRs | Traceability, least-privilege tools, rollback |

## Reference implementation

- Pattern: `patterns/w25-kg-rag/code/`
- ADR: `patterns/w25-kg-rag/adr.md`
- Acme spine: `projects/acme-support/`

## AWS mapping

Neptune traversal then Bedrock generation with cited nodes. See `patterns/w25-kg-rag/cloud-mapping.md`. Verify current names.

## Azure mapping

Cosmos DB Gremlin or graph layer then Foundry answer. See `patterns/w25-kg-rag/cloud-mapping.md`. Verify current names.

## Production checklist

Use the [Production Readiness Checklist](/production-readiness-checklist/).

## Next week

Continue to [w26 Multi-agent reference architecture](/blog/w26-multi-agent-reference/).

## Further reading

- GraphRAG Microsoft research
- Amazon Neptune graph queries — verify

## Disclaimer

Views and examples are my own, for learning purposes, and do not represent my employer.
