#!/usr/bin/env python3
"""Write w07-quality blogs for w08–w26. Do not run on w01–w07."""

from __future__ import annotations

import json
import textwrap
from datetime import date, timedelta
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
CALENDAR = ROOT / "site" / "src" / "data" / "calendar.json"
W07_PUB = date(2026, 12, 12)

# Narrative intros + Apply sections per pattern id
WEEK_NARRATIVE: dict[str, dict[str, str]] = {
    "w08-plan-and-execute": {
        "intro": "Jordan Lee’s Widget Pro motor failed on day 89 — still inside the 90-day warranty Priya published last quarter. Marcus cannot let the agent improvise: finance needs an auditable sequence (warranty → stock → ship) before any write tool runs.",
        "apply": "Adds `projects/acme-support/core/plan_execute.py`: `replacement_parts_plan()`, `approve_plan()`, and `execute_plan()` with drift detection when a step is not on the checklist.",
        "prev": "w07 ReAct",
        "next": "w09 Agent or workflow",
        "prereq_links": "[w07 ReAct](/blog/w07-react/)",
    },
    "w09-agent-or-workflow": {
        "intro": "Black Friday refunds flooded in. A $47 lookup is not a $2,400 refund with inventory compensation. Priya asks Marcus to document which flows stay deterministic workflows and which earn an agent.",
        "apply": "Spine increment is `projects/acme-support/docs/agent-or-workflow-matrix.md` plus pattern sample scoring in `patterns/w09-agent-or-workflow/code/`.",
        "prev": "w08 Plan-and-execute",
        "next": "w10 Tool calling",
        "prereq_links": "[w08 Plan-and-execute](/blog/w08-plan-and-execute/)",
    },
    "w10-tool-calling": {
        "intro": "The model keeps inventing `refund_order` parameters. Marcus formalizes **one** read tool with JSON schema validation before execution — extending the w07 allowlist into typed contracts.",
        "apply": "`projects/acme-support/core/tools_registry.py` exposes `get_order_status` with schema check used by ReAct and future MCP.",
        "prev": "w09 Agent or workflow",
        "next": "w11 MCP servers",
        "prereq_links": "[w09 Agent or workflow](/blog/w09-agent-or-workflow/)",
    },
    "w11-mcp-servers": {
        "intro": "Three teams maintain order, policy, and ticket integrations. Marcus registers them as discoverable MCP-style servers instead of hard-coded imports.",
        "apply": "`projects/acme-support/core/mcp_registry.py` lists servers, tools, and write gates.",
        "prev": "w10 Tool calling",
        "next": "w12 Agentic RAG",
        "prereq_links": "[w10 Tool calling](/blog/w10-tool-calling/)",
    },
    "w12-agentic-rag": {
        "intro": "Every turn triggered search even when Priya’s agents already pasted policy text into the thread. The agent now decides **whether** retrieval is worth the latency.",
        "apply": "`projects/acme-support/core/retrieval/gate.py` skips search when context already contains policy markers.",
        "prev": "w11 MCP servers",
        "next": "w13 Memory",
        "prereq_links": "[w11 MCP servers](/blog/w11-mcp-servers/)",
    },
    "w13-memory-context": {
        "intro": "Jordan opens a second ticket the same week. Without memory, the bot asks for ORD-2044 again. Marcus stores a rolling summary and trims when the token budget is tight — **Acme v1** closes here.",
        "apply": "`projects/acme-support/core/memory.py` persists thread summary + last N turns; tag `v1`.",
        "prev": "w12 Agentic RAG",
        "next": "w14 Q1 retrospective",
        "prereq_links": "[w12 Agentic RAG](/blog/w12-agentic-rag/)",
    },
    "w14-q1-retrospective": {
        "intro": "Priya runs a tabletop: what if returns 10× next season? Marcus exports golden-set stats and publishes the design challenge answer.",
        "apply": "`projects/acme-support/docs/challenges/q1-10x-returns.md` and `core/quarter_metrics.py` summarizing mock drill results.",
        "prev": "w13 Memory",
        "next": "w15 Supervisor",
        "prereq_links": "[w13 Memory](/blog/w13-memory-context/)",
    },
    "w15-supervisor": {
        "intro": "Q2 begins: one generalist prompt cannot serve warranty, billing, and logistics. A supervisor routes each ticket to a specialist worker with narrow tools.",
        "apply": "`projects/acme-support/core/supervisor.py` routes to `PolicyWorker` and `LogisticsWorker`.",
        "prev": "w14 Q1 retrospective",
        "next": "w16 Hierarchical teams",
        "prereq_links": "[w14 Q1 retrospective](/blog/w14-q1-retrospective/)",
    },
    "w16-hierarchical-teams": {
        "intro": "Warranty disputes need a lead agent plus evidence gatherers. Marcus nests a `WarrantyDispute` team under the supervisor with one escalation ID.",
        "apply": "Extends `supervisor.py` with hierarchical delegation to dispute sub-team.",
        "prev": "w15 Supervisor",
        "next": "w17 Handoff swarm",
        "prereq_links": "[w15 Supervisor](/blog/w15-supervisor/)",
    },
    "w17-handoff-swarm": {
        "intro": "Anger score spiked on ticket 8842. The bot must hand off to Sam (tier-2) with customer ID, summary, and trace — not a cold transfer.",
        "apply": "`projects/acme-support/core/handoff.py` builds the handoff envelope.",
        "prev": "w16 Hierarchical teams",
        "next": "w18 Blackboard",
        "prereq_links": "[w16 Hierarchical teams](/blog/w16-hierarchical-teams/)",
    },
    "w18-blackboard": {
        "intro": "Refund case 7041 needs shared evidence: receipts, hypotheses, and status. Specialists read/write a blackboard under append-only rules.",
        "apply": "`projects/acme-support/core/blackboard.py` for refund investigations.",
        "prev": "w17 Handoff swarm",
        "next": "w19 Long-running background agents",
        "prereq_links": "[w17 Handoff swarm](/blog/w17-handoff-swarm/)",
    },
    "w19-long-running-background-agents": {
        "intro": "An overnight inventory API blipped. The case agent must checkpoint after each external call and resume without duplicating shipment.",
        "apply": "`projects/acme-support/core/case_agent.py` with checkpoint store.",
        "prev": "w18 Blackboard",
        "next": "w20 A2A protocol",
        "prereq_links": "[w18 Blackboard](/blog/w18-blackboard/)",
    },
    "w20-a2a-protocol": {
        "intro": "Policy and logistics agents live in separate services. Untyped strings caused mismatched part SKUs last sprint.",
        "apply": "`projects/acme-support/core/a2a.py` defines `RequestParts` and `PartsQuote` messages.",
        "prev": "w19 Long-running background agents",
        "next": "w21 Event-driven agents",
        "prereq_links": "[w19 Long-running background agents](/blog/w19-long-running-background-agents/)",
    },
    "w21-event-driven-agents": {
        "intro": "Support automations should wake on `ticket.created`, not only on chat turns.",
        "apply": "`projects/acme-support/core/events.py` idempotent consumer for ticket events.",
        "prev": "w20 A2A protocol",
        "next": "w22 Saga compensation",
        "prereq_links": "[w20 A2A protocol](/blog/w20-a2a-protocol/)",
    },
    "w22-saga-compensation": {
        "intro": "Refund + reship succeeded until warehouse reported zero stock. Finance needs compensation — undo payment capture when ship fails.",
        "apply": "`projects/acme-support/core/saga.py` forward steps paired with compensators.",
        "prev": "w21 Event-driven agents",
        "next": "w23 Durable execution",
        "prereq_links": "[w21 Event-driven agents](/blog/w21-event-driven-agents/)",
    },
    "w23-durable-execution": {
        "intro": "Lambda recycled mid-saga. In-memory cursors duplicated a charge on replay.",
        "apply": "`projects/acme-support/core/durable.py` persists saga cursor between invocations.",
        "prev": "w22 Saga compensation",
        "next": "w24 Human-in-the-loop",
        "prereq_links": "[w22 Saga compensation](/blog/w22-saga-compensation/)",
    },
    "w24-human-in-the-loop": {
        "intro": "A $2,400 refund recommendation must pause for Priya’s manager — with a structured packet, not a vague Slack ping.",
        "apply": "`projects/acme-support/core/approval.py` queues decisions above threshold.",
        "prev": "w23 Durable execution",
        "next": "w25 KG-RAG",
        "prereq_links": "[w23 Durable execution](/blog/w23-durable-execution/)",
    },
    "w25-kg-rag": {
        "intro": "Widget Pro overheating tickets need product → symptom → policy traversal, not keyword luck.",
        "apply": "`projects/acme-support/core/kg.py` plus `data/kg_edges.json` fixture graph.",
        "prev": "w24 Human-in-the-loop",
        "next": "w26 Multi-agent reference",
        "prereq_links": "[w24 Human-in-the-loop](/blog/w24-human-in-the-loop/)",
    },
    "w26-multi-agent-reference": {
        "intro": "Marcus publishes the end-to-end Acme v2 map — supervisors, bus, memory, MCP, observability — before production-hardening weeks. **v2** releases here.",
        "apply": "`projects/acme-support/docs/v2-reference.md` and `core/platform.py` integration smoke.",
        "prev": "w25 KG-RAG",
        "next": "w27 Q2 retrospective",
        "prereq_links": "[w25 KG-RAG](/blog/w25-kg-rag/)",
    },
}

from generate_week_packs_w08_w26 import WEEK_HOOKS  # noqa: E402


def pub_date_for_index(index: int) -> str:
    d = W07_PUB + timedelta(days=7 * (index + 1))
    return d.isoformat()


def render_blog(w: dict, hook: dict, narrative: dict) -> str:
    wid = w["id"]
    title = f"{w['pattern']}: enterprise agentic architecture"
    desc = textwrap.shorten(hook["hook"], width=155, placeholder="…")
    return f"""---
title: "{title}"
description: "{desc}"
pubDate: {w.get("_pub", "2026-12-19")}
patternWeek: {w["week"]}
level: {w["level"]}
acmeStage: {w["week"]}
readMinutes: 14
---

{hook["hook"]}

## TLDR

- **{w["pattern"]}** — {hook["hook"]}
- {hook["decision"]}
- Acme: {hook["acme"]}
- Top failure mode: {hook["failure"]}
- **Next:** [{narrative["next"]}](/course/).

## What you will learn

- When **{w["pattern"]}** beats simpler patterns on the Acme desk.
- How this week extends the storyline in `projects/acme-support/`.
- Cloud mapping focus: {w["mappingFocus"]}.

## Concepts

| Term | Plain explanation | Why it matters |
|------|-------------------|----------------|
| **Pattern** | {w["pattern"]} | Names the control-flow shape for this week |
| **Acme stage** | {hook["acme"]} | Runnable narrative increment |
| **Grounding** | Corpus + official docs | Avoid invented vendor facts |

## Prerequisites

Builds on {narrative["prereq_links"]}. See [story bible](https://github.com/shiva171289/agentic-ai-architecture/blob/main/projects/acme-support/docs/story-bible.md) for cast and arc.

## Context

**Acme Manufacturing** sells Widget Pro and spare parts direct to consumers. Priya Sharma runs support; Marcus Chen owns the agent platform. All examples use synthetic data in `data/policies.json` and `data/orders.json`.

{narrative["intro"]}

The architecture question for week {w["week"][1:]}: {hook["decision"]}

## Pattern

{hook["hook"]}

Separate plan generation from execution where side effects exist. Instrument latency, cost per step, and structured traces before widening tool permissions.

## Scenario ladder

| Variant | Need | This week | Ships |
|---------|------|-----------|-------|
| Prior weeks | Foundation patterns | No — baseline | w01–{narrative["prev"].split()[0].replace("w", "w0")} |
| **This pattern** | {hook["acme"]} | **Yes** | {w["week"]} |
| Later hardening | Production guardrails | No | w28+ |

## When not to use

Skip when compliance demands a fully deterministic workflow with zero generative variation, when observability cannot attribute failures to a step, or when {hook["failure"].split("—")[0].strip().lower()}.

## Apply it to Acme

{narrative["apply"]}

```bash
cd projects/acme-support && uv sync --extra dev && uv run pytest
```

Pattern sample:

```bash
cd patterns/{wid}/code && uv sync --extra dev && uv run pytest
```

Follow [STAGES.md](https://github.com/shiva171289/agentic-ai-architecture/blob/main/projects/acme-support/STAGES.md) and `git checkout stage-{w["week"]}` after tags publish.

## Architect's notebook

| Field | Notes |
|-------|--------|
| Decision | {hook["decision"]} |
| Rejected alternative | Bigger agent before measuring simpler workflow |
| Top failure mode | {hook["failure"]} |
| Cost hint | Order of $1–5 per 1k runs in mock; measure in staging |
| NFRs | Traceability, least-privilege tools, rollback |

## Reference implementation

- Pattern: `patterns/{wid}/code/`
- ADR: `patterns/{wid}/adr.md`
- Acme spine: `projects/acme-support/`

## AWS mapping

See `patterns/{wid}/cloud-mapping.md`. Focus: **{w["mappingFocus"]}**.

## Azure mapping

See `patterns/{wid}/cloud-mapping.md` for the parallel Azure services.

## Production checklist

Use the [Production Readiness Checklist](/production-readiness-checklist/).

## Next week

Continue to [{narrative["next"]}](/course/).

## Disclaimer

Views and examples are my own, for learning purposes, and do not represent my employer.
"""


def main() -> None:
    cal = json.loads(CALENDAR.read_text(encoding="utf-8"))
    weeks = [x for x in cal["weeks"] if "w08" <= x["week"] <= "w26"]
    for i, w in enumerate(weeks):
        wid = w["id"]
        hook = WEEK_HOOKS[wid]
        narrative = WEEK_NARRATIVE[wid]
        w["_pub"] = pub_date_for_index(i)
        body = render_blog(w, hook, narrative)
        path = ROOT / "patterns" / wid / "blog.md"
        path.write_text(body, encoding="utf-8")
        print("blog", wid)


if __name__ == "__main__":
    main()