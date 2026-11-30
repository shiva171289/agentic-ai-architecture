#!/usr/bin/env python3
"""Scaffold full pattern packs for weeks w08 through w26 from calendar metadata.

WARNING: Do not re-run main() over hand-authored weeks — it overwrites blogs and
stub pattern code. Use render_expanded_blogs_w08_w26.py and scaffold_pattern_code
for updates. WEEK_HOOKS remains the canonical hook/decision/failure reference.
"""

from __future__ import annotations

import json
import shutil
import textwrap
from datetime import date, timedelta
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
CALENDAR = ROOT / "site" / "src" / "data" / "calendar.json"
TEMPLATE_CODE = ROOT / "patterns" / "w02-prompt-chaining" / "code"

W07_PUB = date(2026, 12, 12)

# Week-specific teaching hooks for blogs and pattern samples
WEEK_HOOKS: dict[str, dict[str, str]] = {
    "w08-plan-and-execute": {
        "hook": "The planner writes an ordered checklist once; the executor runs each step with fixed tools.",
        "decision": "Separate plan generation from execution so humans can approve plans before side effects.",
        "failure": "Plan drift — the executor invents steps not in the approved plan.",
        "acme": "Acme plans a replacement-parts flow: verify warranty → check inventory → create shipment.",
        "pattern_fn": "plan_and_execute",
    },
    "w09-agent-or-workflow": {
        "hook": "Not every ticket needs an agent. Score the request and pick workflow or agent up front.",
        "decision": "Document explicit criteria (tool count, branching, human approvals) before defaulting to agents.",
        "failure": "Agent for a job that is a static checklist — unpredictable cost.",
        "acme": "Acme architects a decision matrix: refunds over $500 need workflow; lookups stay agentic.",
        "pattern_fn": "choose_agent_or_workflow",
    },
    "w10-tool-calling": {
        "hook": "Tool calling is the contract layer: typed names, JSON schema, and a pre-execution check.",
        "decision": "Expose `get_order_status` as the first write-free tool with strict schema validation.",
        "failure": "Model invents parameters — blocked only if schema check is enforced in code.",
        "acme": "Acme wires read-only order lookup with explicit allowlist and argument validation.",
        "pattern_fn": "invoke_tool",
    },
    "w11-mcp-servers": {
        "hook": "MCP turns tools into discoverable servers with manifests instead of hard-coded imports.",
        "decision": "Register order and CRM capabilities as MCP resources behind a gateway.",
        "failure": "Shadow servers — unreviewed MCP endpoints in production.",
        "acme": "Acme maintains a small MCP registry: orders (read), policies (read), tickets (write gated).",
        "pattern_fn": "list_mcp_servers",
    },
    "w12-agentic-rag": {
        "hook": "The model decides when retrieval is worth the latency cost.",
        "decision": "Let the agent skip search when the thread already has policy text attached.",
        "failure": "Search spam — agent retrieves on every turn.",
        "acme": "Acme adds a search gate before hybrid retrieval ships in later quarters.",
        "pattern_fn": "agentic_rag",
    },
    "w13-memory-context": {
        "hook": "Memory engineering is what you keep, what you forget, and what you summarize.",
        "decision": "Store customer thread summary + last N messages; summarize when token budget is exceeded.",
        "failure": "Unbounded context — cost and hallucinated history.",
        "acme": "Acme persists thread summary for returning customers on the support portal.",
        "pattern_fn": "update_memory",
    },
    "w14-q1-retrospective": {
        "hook": "Quarter retros inspect Acme v1: what shipped, what broke in mock drills, and the 10× returns challenge.",
        "decision": "Freeze v1 patterns and publish a design challenge before multi-agent work.",
        "failure": "Skipping measurement — you cannot prioritize v2 without v1 golden sets.",
        "acme": "Acme simulates 10× return volume and documents bottlenecks for v2.",
        "pattern_fn": "summarize_quarter",
    },
    "w15-supervisor": {
        "hook": "A supervisor routes work to specialist workers with narrow prompts and tools.",
        "decision": "Introduce a supervisor that delegates policy vs logistics sub-agents.",
        "failure": "Supervisor does the work itself — no specialization benefit.",
        "acme": "Acme supervisor sends warranty questions to PolicyWorker and shipping to LogisticsWorker.",
        "pattern_fn": "supervisor_route",
    },
    "w16-hierarchical-teams": {
        "hook": "Nested teams mirror org charts: lead agent, domain agents, and shared escalation paths.",
        "decision": "Model warranty disputes as a sub-team under the support supervisor.",
        "failure": "Circular handoffs between peers without a lead.",
        "acme": "Acme nests WarrantyDispute under Supervisor with a single escalation ID.",
        "pattern_fn": "hierarchical_delegate",
    },
    "w17-handoff-swarm": {
        "hook": "Handoffs move session state to humans or peer agents with an explicit payload.",
        "decision": "Define a handoff envelope: customer ID, thread summary, open actions.",
        "failure": "Context loss at handoff — human starts cold.",
        "acme": "Acme hands high-anger threads to human tier-2 with full trace attached.",
        "pattern_fn": "handoff",
    },
    "w18-blackboard": {
        "hook": "A blackboard is shared mutable state that specialists read and write under locks.",
        "decision": "Use a refund investigation board storing evidence, hypotheses, and status.",
        "failure": "Race conditions — two agents overwrite conclusions.",
        "acme": "Acme blackboard tracks refund case 7041 with append-only evidence log.",
        "pattern_fn": "blackboard_write",
    },
    "w19-long-running-background-agents": {
        "hook": "Background agents checkpoint progress and resume after restarts.",
        "decision": "Run durable case agents with explicit checkpoint after each external call.",
        "failure": "Duplicate side effects after replay without idempotent tools.",
        "acme": "Acme case agent resumes order investigation after worker restart.",
        "pattern_fn": "checkpoint_step",
    },
    "w20-a2a-protocol": {
        "hook": "Agent-to-agent messages need schemas, correlation IDs, and timeouts.",
        "decision": "Post typed messages between PolicyAgent and LogisticsAgent APIs.",
        "failure": "Untyped strings — agents misparse each other's outputs.",
        "acme": "Acme defines `RequestParts` and `PartsQuote` message contracts.",
        "pattern_fn": "a2a_send",
    },
    "w21-event-driven-agents": {
        "hook": "Event-driven agents wake on bus events instead of chat turns only.",
        "decision": "Trigger workflow when `ticket.created` fires with severity metadata.",
        "failure": "Double processing without idempotent consumers.",
        "acme": "Acme subscribes support automations to ticket-created events.",
        "pattern_fn": "on_event",
    },
    "w22-saga-compensation": {
        "hook": "Sagas pair forward steps with compensating actions when a step fails.",
        "decision": "Model refund + reship as saga with explicit undo for payment capture.",
        "failure": "Partial refund without compensation — money and inventory diverge.",
        "acme": "Acme saga refunds payment then cancels shipment on inventory failure.",
        "pattern_fn": "run_saga",
    },
    "w23-durable-execution": {
        "hook": "Durable execution engines persist orchestration state across process crashes.",
        "decision": "Checkpoint saga steps in the orchestrator, not only in agent memory.",
        "failure": "In-memory only state — replay from step one duplicates charges.",
        "acme": "Acme stores saga cursor in durable store between Lambda invocations.",
        "pattern_fn": "durable_run",
    },
    "w24-human-in-the-loop": {
        "hook": "Humans approve high-impact actions; agents prepare the packet.",
        "decision": "Require approval for refunds above threshold with audit trail.",
        "failure": "Approval UI without structured payload — humans re-research.",
        "acme": "Acme queues $2k refund recommendations for manager approve/deny.",
        "pattern_fn": "request_approval",
    },
    "w25-kg-rag": {
        "hook": "Knowledge-graph RAG traverses product–symptom–policy edges before generation.",
        "decision": "Query graph for symptom `overheating` → model SKUs → link warranty clause.",
        "failure": "Graph stale — correct traversal, wrong policy node.",
        "acme": "Acme links Widget Pro symptoms to return policy nodes.",
        "pattern_fn": "kg_retrieve",
    },
    "w26-multi-agent-reference": {
        "hook": "v2 reference architecture maps supervisors, buses, memory, MCP, and observability.",
        "decision": "Publish end-to-end map for Acme v2 before production-hardening weeks.",
        "failure": "Diagram without ownership — no team maintains each box.",
        "acme": "Acme documents the full multi-agent support map and pins v2 tag.",
        "pattern_fn": "reference_health",
    },
}

PATTERN_PY = '''"""Week {week_num} pattern sample: {pattern_name}."""

from __future__ import annotations

from dataclasses import dataclass, field


@dataclass
class RunResult:
    output: str
    steps: list[str] = field(default_factory=list)


def run_pattern(input_text: str) -> RunResult:
    """Demonstrate `{pattern_fn}` in mock mode for Acme Support."""
    text = input_text.strip().lower()
    steps: list[str] = []
    hook = {hook_repr!r}

    if not text:
        return RunResult("Provide a support request.", steps)

    steps.append("parse_request")
    steps.append({pattern_fn!r})
    conclusion = f"{{hook}} Applied to: {{input_text[:80]}}"
    return RunResult(conclusion, steps)
'''

TEST_PY = '''from core.pattern import run_pattern


def test_run_pattern_produces_steps():
    r = run_pattern("Customer asks about order ORD-1001")
    assert r.steps
    assert "parse_request" in r.steps


def test_empty_request():
    r = run_pattern("  ")
    assert "Provide" in r.output
'''

BLOG_TEMPLATE = """---
title: "{title}"
description: "{description}"
pubDate: {pub_date}
patternWeek: {week}
level: {level}
acmeStage: {week}
readMinutes: 12
---

{hook}

## TLDR

- **{pattern}** — {hook}
- {decision}
- Acme focus: {acme}
- Top failure mode: {failure}
- **Next:** see the following week in the course map.

## What you will learn

- When to apply **{pattern}** in an enterprise support platform.
- How this week extends the Acme storyline in `projects/acme-support/`.
- AWS and Azure shapes for `{mapping}`.

## Concepts

| Term | Plain explanation | Why it matters |
|------|-------------------|----------------|
| **Pattern** | {pattern} | Names the control-flow shape for this week |
| **Acme stage** | {acme} | Runnable narrative increment |
| **Grounding** | Corpus + official docs | Avoid invented vendor facts |

## Prerequisites

Review prior published weeks on the [course map](/course/). Week 1 starts at [augmented LLM](/blog/w01-augmented-llm/).

## Context

Acme Support grows each week. {acme}

## Pattern

{hook}

In production you instrument latency, cost per step, and structured traces before widening tool permissions.

## Architecture

See `diagram.mmd` in this pattern folder. Logical flow: user request → orchestrator → pattern-specific steps → guarded tools → reply.

## Scenario ladder

| Variant | Status | Notes |
|---------|--------|-------|
| Mock sample | **This week** | `patterns/{id}/code/` |
| Managed cloud runtime | Later | Map via `cloud-mapping.md` |
| Full Acme stage | **This week** | Summarized in STAGES.md |

## When not to use

Skip or defer when compliance demands a fully deterministic workflow with zero generative variation, or when observability cannot attribute failures to a step.

## Try it

```bash
cd patterns/{id}/code && uv sync --extra dev && uv run pytest
```

Follow the Acme spine at `projects/acme-support/` and [STAGES.md](https://github.com/shiva171289/agentic-ai-architecture/blob/main/projects/acme-support/STAGES.md).

## Architect's notebook

| Field | Notes |
|-------|--------|
| Decision | {decision} |
| Rejected alternative | Bigger agent before measuring simpler workflow |
| Top failure mode | {failure} |
| Cost hint | Order of $1–5 per 1k runs in mock; measure in staging |
| NFRs | Traceability, least-privilege tools, rollback |

## Reference implementation

- Pattern: `patterns/{id}/code/`
- ADR: `patterns/{id}/adr.md`

## AWS mapping

See `cloud-mapping.md`. Typical mapping focus: **{mapping}**.

## Azure mapping

See `cloud-mapping.md` for the parallel Azure services.

## Production checklist

Use the [Production Readiness Checklist](/production-readiness-checklist/).

## Next week

Continue on the [course map](/course/) to the next published lesson.

## Disclaimer

Views and examples are my own, for learning purposes, and do not represent my employer.
"""

ADR_TEMPLATE = """# ADR — {pattern}

**Status:** accepted  
**Week:** {week}

## Context

{acme}

## Decision

{decision}

## Consequences

### Positive

- Teachable increment on the Acme spine
- Mock tests without cloud API keys

### Negative / risks

- {failure}
"""


def write_file(path: Path, content: str) -> None:
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(content, encoding="utf-8")


def copy_code_pack(dest: Path, week_id: str, hook: dict) -> None:
    if dest.exists():
        shutil.rmtree(dest)
    shutil.copytree(
        TEMPLATE_CODE,
        dest,
        ignore=shutil.ignore_patterns(".venv", "__pycache__", ".pytest_cache", "uv.lock"),
    )
    name = week_id.replace("-", "_")
    (dest / "pyproject.toml").write_text(
        (dest / "pyproject.toml")
        .read_text(encoding="utf-8")
        .replace("w02-prompt-chaining", name),
        encoding="utf-8",
    )
    (dest / "core" / "pattern.py").write_text(
        PATTERN_PY.format(
            week_num=hook.get("week", "wNN"),
            pattern_name=week_id,
            pattern_fn=hook["pattern_fn"],
            hook_repr=hook["hook"],
        ),
        encoding="utf-8",
    )
    (dest / "tests" / "test_pattern.py").write_text(TEST_PY, encoding="utf-8")
    readme = dest / "README.md"
    readme.write_text(
        f"# {week_id} pattern code\n\nMock-mode sample for **{hook['pattern_fn']}**. Run `uv sync --extra dev && uv run pytest`.\n",
        encoding="utf-8",
    )


def pub_date_for_index(index: int) -> str:
    d = W07_PUB + timedelta(days=7 * (index + 1))
    return d.isoformat()


def main() -> None:
    cal = json.loads(CALENDAR.read_text(encoding="utf-8"))
    weeks = [w for w in cal["weeks"] if w["week"] >= "w08" and w["week"] <= "w26"]
    start_idx = 0  # w08 is first after w07

    for i, w in enumerate(weeks):
        wid = w["id"]
        hook = WEEK_HOOKS.get(wid)
        if not hook:
            raise SystemExit(f"Missing WEEK_HOOKS for {wid}")

        root = ROOT / "patterns" / wid
        pub = pub_date_for_index(i)
        title = f"{w['pattern']}: enterprise agentic architecture"
        desc = textwrap.shorten(hook["hook"], width=155, placeholder="…")

        write_file(
            root / "blog.md",
            BLOG_TEMPLATE.format(
                title=title,
                description=desc,
                pub_date=pub,
                week=w["week"],
                level=w["level"],
                pattern=w["pattern"],
                hook=hook["hook"],
                decision=hook["decision"],
                failure=hook["failure"],
                acme=hook["acme"],
                mapping=w["mappingFocus"],
                id=wid,
            ),
        )
        write_file(
            root / "adr.md",
            ADR_TEMPLATE.format(
                pattern=w["pattern"],
                week=w["week"],
                acme=hook["acme"],
                decision=hook["decision"],
                failure=hook["failure"],
            ),
        )
        write_file(
            root / "brief.md",
            f"# Brief — {w['week']}\n\n**Pattern:** {w['pattern']}\n\n{hook['hook']}\n",
        )
        write_file(
            root / "cloud-mapping.md",
            f"# Cloud mapping — {w['week']}\n\n**Focus:** {w['mappingFocus']}\n\nVerify service names in current AWS and Azure documentation before production.\n",
        )
        write_file(
            root / "scenario-ladder.md",
            f"# Scenario ladder — {w['week']}\n\n| Step | Mock sample | Managed |\n|------|-------------|----------|\n| 1 | patterns/{wid}/code | Later |\n",
        )
        write_file(
            root / "linkedin.md",
            f"# LinkedIn — {w['week']}\n\nHook: {hook['hook']}\n",
        )
        write_file(
            root / "carousel.md",
            f"# Carousel — {w['week']}\n\n1. Problem\n2. Pattern\n3. Acme\n4. AWS/Azure\n5. Try the repo\n",
        )
        write_file(
            root / "diagram-flows.md",
            f"# Diagram flows — {w['week']}\n\nSee `diagram.mmd`.\n",
        )
        safe_pattern = w["pattern"].replace('"', "'")
        write_file(
            root / "diagram.mmd",
            f"""flowchart LR
    User[User] --> Orch[Orchestrator]
    Orch --> Pattern["{safe_pattern}"]
    Pattern --> Tools[Tools]
    Tools --> Reply[Reply]
""",
        )
        copy_code_pack(root / "code", wid, {**hook, "week": w["week"]})
        print("wrote", wid)


if __name__ == "__main__":
    main()