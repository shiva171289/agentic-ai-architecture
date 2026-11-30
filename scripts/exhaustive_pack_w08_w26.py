#!/usr/bin/env python3
"""Expand w08–w26 pattern packs to W05–W07 depth: ADR, blog, diagrams, cloud-mapping, briefs."""

from __future__ import annotations

import json
import sys
import textwrap
from datetime import date, timedelta
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT / "scripts"))

from generate_week_packs_w08_w26 import WEEK_HOOKS, W07_PUB  # noqa: E402
from render_expanded_blogs_w08_w26 import WEEK_NARRATIVE  # noqa: E402

CALENDAR = ROOT / "site" / "src" / "data" / "calendar.json"

RESEARCH: dict[str, dict[str, list[str]]] = {
    "w08-plan-and-execute": {
        "refs": [
            "Anthropic Building effective agents — plan in code where steps are fixed",
            "LangGraph plan-and-execute tutorials — verify current docs",
            "LLMCompiler / plan-and-execute survey papers — plan drift mitigation",
        ],
        "prior": "w07 ReAct lets the model choose tools at runtime; side-effect flows need an approved plan first.",
        "aws": "Bedrock AgentCore or Agents Classic orchestration with Step Functions for fixed post-plan steps; store approved plan in DynamoDB before tool Lambdas run.",
        "azure": "Foundry Agent Service plus Durable Functions orchestrator; plan artifact in orchestrator state; Activity Functions execute each checklist step.",
    },
    "w09-agent-or-workflow": {
        "refs": [
            "Anthropic — workflows have predefined code paths; agents direct their own process",
            "AWS prescriptive guidance on when to use Step Functions vs autonomous agents",
            "Microsoft Learn — choose deterministic workflow vs agentic extension",
        ],
        "prior": "w08 separates plan from execution; not every ticket needs that flexibility.",
        "aws": "Decision matrix maps high-value refunds to Step Functions with human tasks; lookups stay on AgentCore runtime.",
        "azure": "Logic Apps / Durable for deterministic refunds; Foundry agents for open-ended threads.",
    },
    "w10-tool-calling": {
        "refs": [
            "OpenAI function calling / tool use schema docs",
            "Gorilla — API hallucination risk",
            "Bedrock Converse API toolConfig — verify parameter",
        ],
        "prior": "w07–w09 defined when agents run; this week hardens the tool contract.",
        "aws": "Bedrock tool_use blocks → Lambda with JSON schema validation; IAM scoped read on order table.",
        "azure": "Foundry function-call blocks → Azure Functions with Pydantic validation; managed identity read.",
    },
    "w11-mcp-servers": {
        "refs": [
            "Model Context Protocol specification — modelcontextprotocol.io",
            "Anthropic MCP announcement and security guidance",
            "AWS AgentCore Gateway MCP patterns — verify docs",
        ],
        "prior": "w10 registers tools in code; MCP externalizes discovery for multiple teams.",
        "aws": "AgentCore Gateway exposes reviewed MCP servers; private registry in code matches production allowlist.",
        "azure": "Azure API Management MCP endpoint or Foundry Toolbox grouping tools behind one MCP URL.",
    },
    "w12-agentic-rag": {
        "refs": [
            "Self-RAG / Active RAG papers — when to retrieve",
            "AWS Bedrock Knowledge Bases agentic retrieval — verify",
            "Azure AI Search agentic retrieval patterns — verify",
        ],
        "prior": "w01 retrieval always ran; agents should skip search when context suffices.",
        "aws": "Agent decides retrieve yes/no → Bedrock KB retrieve API only when gate opens.",
        "azure": "Agent gate → Azure AI Search hybrid query when thread lacks policy markers.",
    },
    "w13-memory-context": {
        "refs": [
            "Letta / memory engineering blog posts — summarize and trim",
            "AWS AgentCore Memory — verify product name",
            "Azure Foundry thread stores — verify limits",
        ],
        "prior": "w12 gates retrieval; memory decides what persists across sessions.",
        "aws": "AgentCore Memory or DynamoDB thread summary + S3 transcript archive.",
        "azure": "Foundry threads + Cosmos summary document with token budget trim.",
    },
    "w14-q1-retrospective": {
        "refs": [
            "Golden set eval basics — offline accuracy before v2",
            "Design challenge facilitation — architecture review formats",
        ],
        "prior": "w01–w13 complete Acme v1; measure before multi-agent expansion.",
        "aws": "Export mock drill metrics from CloudWatch custom metrics dashboard.",
        "azure": "Application Insights queries for v1 latency/cost baselines.",
    },
    "w15-supervisor": {
        "refs": [
            "OpenAI multi-agent supervisor pattern cookbooks",
            "LangGraph supervisor node examples",
            "VMAO verifier at orchestration level",
        ],
        "prior": "v1 single agent path; Q2 needs specialists.",
        "aws": "Supervisor agent on AgentCore delegates to specialist Lambdas / child agents.",
        "azure": "Foundry supervisor routing to worker agents with narrow tool sets.",
    },
    "w16-hierarchical-teams": {
        "refs": [
            "CrewAI hierarchical process — lead delegates to roles",
            "Microsoft multi-agent nested orchestration docs",
        ],
        "prior": "w15 flat supervisor; disputes need nested team.",
        "aws": "Parent agent spawns child runtime sessions with scoped credentials.",
        "azure": "Nested Durable orchestrations or child Foundry agents under team lead.",
    },
    "w17-handoff-swarm": {
        "refs": [
            "OpenAI Agents SDK handoff patterns",
            "Human agent transfer payloads in contact center APIs",
        ],
        "prior": "Automated paths fail on high-anger or policy edge cases.",
        "aws": "Handoff payload to Amazon Connect / custom tier-2 API with trace S3 URI.",
        "azure": "Handoff to Dynamics / custom API with Application Insights correlation.",
    },
    "w18-blackboard": {
        "refs": [
            "Blackboard architecture (AI classical)",
            "Shared state in multi-agent refund investigations",
        ],
        "prior": "Specialists need shared mutable investigation state.",
        "aws": "DynamoDB blackboard item per case; conditional writes for append-only evidence.",
        "azure": "Cosmos DB document per case with etag concurrency.",
    },
    "w19-long-running-background-agents": {
        "refs": [
            "AWS Lambda durable functions / checkpointing — verify",
            "Bedrock long-running sessions on AgentCore",
            "Azure Durable Entities for agent state",
        ],
        "prior": "Investigations exceed one chat turn or one Lambda timeout.",
        "aws": "AgentCore runtime long session + checkpoint after external inventory API.",
        "azure": "Durable orchestration with timers; resume without duplicate shipment.",
    },
    "w20-a2a-protocol": {
        "refs": [
            "Google A2A protocol announcement — typed agent messages",
            "JSON Schema for inter-agent contracts",
        ],
        "prior": "Agents split across services; strings caused SKU mismatches.",
        "aws": "API Gateway + EventBridge between agent Lambdas with JSON schema validation.",
        "azure": "Service Bus or HTTP APIs between Foundry agents with schema registry.",
    },
    "w21-event-driven-agents": {
        "refs": [
            "AWS EventBridge agent trigger patterns",
            "Azure Event Grid idempotent consumers",
        ],
        "prior": "Chat-only triggers miss ticket backlog events.",
        "aws": "EventBridge rule on ticket.created → AgentCore / Step Functions entry.",
        "azure": "Event Grid subscription → Functions → agent workflow.",
    },
    "w22-saga-compensation": {
        "refs": [
            "Microservices sagas — forward + compensate",
            "AWS Step Functions saga pattern docs",
        ],
        "prior": "Refund + reship spans payment and warehouse.",
        "aws": "Step Functions saga with compensating Lambda for payment void.",
        "azure": "Durable Functions saga with compensation activities.",
    },
    "w23-durable-execution": {
        "refs": [
            "Durable Functions deterministic replay",
            "Temporal / Step Functions comparison — verify current",
        ],
        "prior": "w22 sagas need cursor persisted across crashes.",
        "aws": "Step Functions execution history as source of truth; no in-memory cursor.",
        "azure": "Durable Functions orchestration state in storage account.",
    },
    "w24-human-in-the-loop": {
        "refs": [
            "Human-in-the-loop ML ops patterns applied to refunds",
            "Amazon A2I-style review queues — analog",
        ],
        "prior": "High-value refunds cannot auto-execute.",
        "aws": "Step Functions Task Token + approval API; SNS to manager.",
        "azure": "Durable external event wait + Power Automate approval.",
    },
    "w25-kg-rag": {
        "refs": [
            "GraphRAG Microsoft research",
            "Amazon Neptune graph queries — verify",
        ],
        "prior": "Vector-only RAG missed product–symptom–policy edges.",
        "aws": "Neptune traversal then Bedrock generation with cited nodes.",
        "azure": "Cosmos DB Gremlin or graph layer then Foundry answer.",
    },
    "w26-multi-agent-reference": {
        "refs": [
            "Enterprise agent reference architectures (AWS/Azure well-architected lenses)",
            "NIST AI RMF for multi-agent ownership",
        ],
        "prior": "w15–w25 introduced supervisors, bus, memory, MCP, sagas.",
        "aws": "Single reference diagram: ingress, supervisor, MCP gateway, memory, observability.",
        "azure": "Parallel map: APIM, Foundry agents, Service Bus, App Insights.",
    },
}

ALTERNATIVE_ROWS: dict[str, list[tuple[str, str, str]]] = {
    "default": [
        ("Single augmented call (w01)", "Lowest latency and cost", "Cannot express this control shape"),
        ("Fixed workflow only", "Deterministic and auditable", "Cannot handle open-ended branch points"),
        ("Full multi-agent fleet (w26)", "Covers complex domains", "Premature before measuring simpler path"),
        ("This week's pattern", "Matches Acme stage need", "More moving parts to operate and eval"),
    ],
    "w09-agent-or-workflow": [
        ("Agent for every ticket", "One runtime to operate", "Unpredictable cost on static checklists"),
        ("Workflow only", "Cheap and auditable", "Cannot handle ambiguous customer phrasing"),
        ("Plan-and-execute (w08)", "Good for side effects", "Overkill for read-only lookups"),
        ("Decision matrix (this ADR)", "Right shape per request class", "Requires maintenance of criteria"),
    ],
    "w14-q1-retrospective": [
        ("Skip retrospective", "Saves a week", "v2 priorities become guesswork"),
        ("Full rewrite", "Clean slate", "Throws away measured v1 learnings"),
        ("Measure + challenge (this ADR)", "Informs v2 backlog", "Timeboxed facilitator effort"),
    ],
    "w26-multi-agent-reference": [
        ("Per-team diagrams only", "Fast locally", "No integration view for security review"),
        ("Buy managed suite only", "Less glue code", "Locks architecture to one vendor narrative"),
        ("Reference map (this ADR)", "Onboarding and audit artifact", "Must assign owner per box"),
    ],
}

DIAGRAMS: dict[str, str] = {
    "w08-plan-and-execute": """flowchart TB
  req[Customer request]
  plan[Planner LLM]
  appr[Human approve plan]
  store[(Approved plan store)]
  exec[Executor steps]
  tool[Tools read-only then gated write]
  req --> plan --> appr --> store
  store --> exec
  exec --> tool
  tool --> exec
%% AWS: plan in DynamoDB; Step Functions executes steps
%% Azure: Durable orchestrator; plan in orchestration state""",
    "w09-agent-or-workflow": """flowchart LR
  t[Ticket]
  score[Score criteria]
  wf[Workflow engine]
  ag[Agent runtime]
  t --> score
  score -->|deterministic| wf
  score -->|open-ended| ag""",
    "w10-tool-calling": """flowchart TB
  m[Model tool_use]
  val[Schema validator]
  allow[Allowlist check]
  fn[Tool handler]
  m --> val --> allow --> fn""",
    "w11-mcp-servers": """flowchart LR
  ag[Agent]
  gw[MCP Gateway]
  s1[Orders MCP]
  s2[Policy MCP]
  ag --> gw --> s1
  gw --> s2""",
    "w12-agentic-rag": """flowchart TB
  turn[Turn]
  gate{Need search?}
  rag[RAG retrieve]
  ans[Answer]
  turn --> gate
  gate -->|yes| rag --> ans
  gate -->|no| ans""",
    "w13-memory-context": """flowchart LR
  msg[New message]
  sum[Summarize if over budget]
  mem[(Thread memory)]
  msg --> mem --> sum --> mem""",
    "w14-q1-retrospective": """flowchart LR
  v1[Acme v1 patterns]
  metrics[Quarter metrics]
  ch[10x challenge doc]
  v1 --> metrics --> ch""",
    "w15-supervisor": """flowchart TB
  sup[Supervisor]
  p[PolicyWorker]
  l[LogisticsWorker]
  sup --> p
  sup --> l""",
    "w16-hierarchical-teams": """flowchart TB
  sup[Supervisor]
  lead[Warranty lead]
  w1[Evidence worker]
  w2[Policy worker]
  sup --> lead --> w1
  lead --> w2""",
    "w17-handoff-swarm": """flowchart LR
  bot[Agent]
  env[Handoff envelope]
  human[Human tier-2]
  bot --> env --> human""",
    "w18-blackboard": """flowchart TB
  bb[(Blackboard)]
  a1[Specialist A]
  a2[Specialist B]
  a1 --> bb
  a2 --> bb
  bb --> a1""",
    "w19-long-running-background-agents": """flowchart LR
  run[Case agent]
  ck[Checkpoint]
  ext[External API]
  run --> ext --> ck --> run""",
    "w20-a2a-protocol": """flowchart LR
  pa[Policy agent]
  sch[JSON schema bus]
  la[Logistics agent]
  pa --> sch --> la""",
    "w21-event-driven-agents": """flowchart LR
  bus[Event bus]
  cons[Idempotent consumer]
  ag[Agent workflow]
  bus --> cons --> ag""",
    "w22-saga-compensation": """flowchart TB
  s1[Charge]
  s2[Ship]
  c1[Compensate charge]
  s1 --> s2
  s2 -.->|fail| c1""",
    "w23-durable-execution": """flowchart LR
  orch[Orchestrator]
  dur[(Durable state)]
  step[Activity step]
  orch --> dur --> step --> orch""",
    "w24-human-in-the-loop": """flowchart LR
  rec[Recommendation]
  q[Approval queue]
  mgr[Manager]
  rec --> q --> mgr""",
    "w25-kg-rag": """flowchart LR
  q[Query]
  g[Graph traverse]
  gen[Generate]
  q --> g --> gen""",
    "w26-multi-agent-reference": """flowchart TB
  ing[Ingress]
  sup[Supervisor]
  mcp[MCP gateway]
  mem[Memory]
  obs[Observability]
  ing --> sup
  sup --> mcp
  sup --> mem
  mcp --> obs""",
}


def pub_date_for_index(index: int) -> str:
    d = W07_PUB + timedelta(days=7 * (index + 1))
    return d.isoformat()


def next_href(weeks: list[dict], idx: int) -> tuple[str, str]:
    if idx + 1 < len(weeks):
        nxt = weeks[idx + 1]
        label = f"{nxt['week']} {nxt['pattern']}"
        return f"/blog/{nxt['id']}/", label
    return "/course/", "course map"


def alt_rows(wid: str) -> list[tuple[str, str, str]]:
    return ALTERNATIVE_ROWS.get(wid, ALTERNATIVE_ROWS["default"])


def write_adr(path: Path, w: dict, hook: dict, res: dict) -> None:
    rows = alt_rows(w["id"])
    alt_table = "\n".join(f"| {a} | {b} | {c} |" for a, b, c in rows)
    refs = "\n".join(f"- {r}" for r in res["refs"])
    body = f"""# ADR — {w["pattern"]}

**Status:** accepted  
**Week:** {w["week"]}

## Context

{res["prior"]}

{hook["acme"]}

Constraints for Acme Support:

- Latency: stay within the existing p95 budget for tier-1 replies unless the pattern adds explicit async paths.
- Cost: every extra model call or orchestration step must be attributable in traces.
- Evaluation: golden sets must name which step failed, not only final answer quality.
- Governance: writes stay behind approval gates; this week may add reads or planning artifacts only unless the calendar says otherwise.

## Decision

We adopt **{w["pattern"]}** for this stage:

{hook["decision"]}

Operational detail: {hook["hook"]}

## Alternatives considered

| Option | Pros | Cons |
|--------|------|------|
{alt_table}

## When NOT to use

- A simpler published pattern (w01–{w["week"]}) already meets the measured quality bar.
- Compliance requires a fully deterministic path with zero generative branching.
- Observability cannot attribute failures to a step in this pattern.
- The team has not defined rollback for {hook["failure"].split("—")[0].strip().lower()}.

## Consequences

### Positive

- Teachable increment on the Acme spine with pytest coverage.
- Cloud mapping focus: {w["mappingFocus"]}.
- Aligns with corpus guidance summarized in the brief.

### Negative / risks

- {hook["failure"]}
- Additional surfaces to monitor compared with the prior week.
- Evaluation sets must expand to cover the new control shape.

## Failure modes

- **Primary:** {hook["failure"]}
- **Silent quality drop:** mock tests pass but production traffic exposes a missing branch — mitigate with canary prompts in offline eval.
- **Runaway cost:** unbounded loops or fan-out — mitigate with caps in code, not prompts only.
- **Cross-boundary trust:** treat outputs from tools, workers, or MCP servers as untrusted input to the next step.

## Security notes

- Least-privilege credentials per tool, worker, and MCP server.
- No new write permissions without an approval workflow (w24+ for high impact).
- Log plan, tool args, and handoffs for audit; redact PII in shared stores.
- Review MCP and A2A endpoints in the same change window as IAM / RBAC updates.

## Cost / latency (order of magnitude)

- Mock mode: pennies per thousand runs on a laptop; use for pedagogy only.
- Managed cloud: dominated by model tokens plus orchestration overhead; measure per-step in staging.
- {w["pattern"]} may add one or more serial steps versus the prior week — budget accordingly.

## Research grounding

{refs}

## Open questions

- Vendor feature names change frequently — verify AWS and Azure docs before production.
- No single canonical benchmark for this pattern on Acme-sized traffic — build a week-specific golden set.

## Decision summary

{hook["decision"]} Measure {hook["failure"].split("—")[0].strip()} before widening permissions.
"""
    path.write_text(body, encoding="utf-8")


def write_cloud(path: Path, w: dict, res: dict) -> None:
    body = f"""# Cloud mapping — {w["week"]}

**Focus:** {w["mappingFocus"]}

## AWS (sketch)

{res["aws"]}

Typical building blocks: Amazon Bedrock (models), AWS Lambda (tools), AWS Step Functions (deterministic segments), Amazon DynamoDB (state), Amazon EventBridge (events), CloudWatch and X-Ray (observability). **Verify current service names and limits in AWS documentation.**

## Azure (sketch)

{res["azure"]}

Typical building blocks: Microsoft Foundry (models and agents), Azure Functions (tools), Durable Functions (orchestration), Azure Cosmos DB (state), Azure Event Grid (events), Application Insights (observability). **Verify current service names and limits in Microsoft Learn.**

## Mapping discipline

- Keep the deterministic spine in the workflow engine; keep generative steps at the edges.
- One identity per tool handler; no shared admin keys on agent hosts.
- Export traces that include week id `{w["week"]}` for cost allocation in mock drills.
"""
    path.write_text(body, encoding="utf-8")


def write_brief(path: Path, w: dict, hook: dict, res: dict) -> None:
    refs = "\n".join(f"- {r}" for r in res["refs"])
    body = f"""# Brief — {w["week"]}

**Pattern:** {w["pattern"]}  
**Level:** {w["level"]}  
**Mapping focus:** {w["mappingFocus"]}

## Problem

{hook["acme"]}

## Hook

{hook["hook"]}

## Decision thrust

{hook["decision"]}

## Top failure mode

{hook["failure"]}

## Sources to verify (web / corpus)

{refs}

## Out of scope this week

Production hardening (w28+), multi-cloud reference (w51), and ERP integrations (w41+).
"""
    path.write_text(body, encoding="utf-8")


def write_diagram_flows(path: Path, w: dict, hook: dict) -> None:
    body = f"""# Diagram flows — {w["week"]}

| Flow | Behavior |
|------|----------|
| Happy path | {hook["hook"]} |
| Failure path | {hook["failure"]} |
| Acme stage | {hook["acme"]} |

Walk each box in `diagram.mmd` in the blog **Architecture** section. AWS and Azure deployment views are in Mermaid comments.
"""
    path.write_text(body, encoding="utf-8")


def write_blog(
    path: Path, w: dict, hook: dict, narrative: dict, res: dict, pub: str, next_link: str, next_label: str
) -> None:
    title = f"{w['pattern']}: enterprise agentic architecture"
    desc = textwrap.shorten(hook["hook"], width=155, placeholder="…")
    refs_md = "\n".join(f"- {r}" for r in res["refs"])
    body = f"""---
title: "{title}"
description: "{desc}"
pubDate: {pub}
patternWeek: {w["week"]}
level: {w["level"]}
acmeStage: {w["week"]}
readMinutes: 16
---

{narrative["intro"]}

Priya and Marcus are not chasing novelty — they are sequencing patterns so each week's failure mode is visible before the next permission is granted. That discipline is why the mock tests stay small and the ADR is written before the blog.

## TLDR

- **{w["pattern"]}** — {hook["hook"]}
- {hook["decision"]}
- Acme: {hook["acme"]}
- Top failure mode: {hook["failure"]}
- **Next:** [{next_label}]({next_link})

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

**Acme Manufacturing** sells Widget Pro and spare parts direct to consumers. Priya Sharma runs support; Marcus Chen owns the agent platform. Synthetic data lives in `data/policies.json` and `data/orders.json`.

{res["prior"]}

The architecture question for {w["week"]}: {hook["decision"]}

## Pattern

{hook["hook"]}

{hook["decision"]} Instrument latency, cost per step, and structured traces before widening tool permissions.

## Architecture

See `diagram.mmd` in this pattern folder and the rendered SVG on the lesson page.

**Logical walkthrough**

1. Request enters the channel with customer and product context.
2. The **{w["pattern"]}** shape applies: {textwrap.shorten(hook["hook"], width=120, placeholder="…")}
3. Tools and external calls run under least privilege; writes stay gated.
4. The reply includes attributable steps so offline eval can blame the right box.

**Failure path:** {hook["failure"]}

## Scenario ladder

| Variant | Need | This week | Ships |
|---------|------|-----------|-------|
| Prior patterns | Baseline control flow | No — see earlier weeks | through {narrative["prev"].split()[0]} |
| **This pattern** | {textwrap.shorten(hook["acme"], width=80, placeholder="…")} | **Yes** | {w["week"]} |
| Later hardening | Production guardrails | No | w28+ |

## When not to use

Skip when compliance demands a fully deterministic workflow with zero generative variation, when observability cannot attribute failures to a step, or when {hook["failure"].split("—")[0].strip().lower()}.

## Try it

{narrative["apply"]}

```bash
cd projects/acme-support && uv sync --extra dev && uv run pytest
```

Pattern sample:

```bash
cd patterns/{w["id"]}/code && uv sync --extra dev && uv run pytest
```

Follow [STAGES.md](https://github.com/shiva171289/agentic-ai-architecture/blob/main/projects/acme-support/STAGES.md) and `git checkout stage-{w["week"]}` after tags publish.

## Architect's notebook

| Field | Notes |
|-------|--------|
| Decision | {hook["decision"]} |
| Rejected alternative | Defaulting to a bigger agent before measuring this pattern |
| Top failure mode | {hook["failure"]} |
| Cost hint | Order of $1–5 per 1k mock runs; measure per-step in staging |
| NFRs | Traceability, least-privilege tools, rollback |

## Reference implementation

- Pattern: `patterns/{w["id"]}/code/`
- ADR: `patterns/{w["id"]}/adr.md`
- Acme spine: `projects/acme-support/`

## AWS mapping

{res["aws"]} See `patterns/{w["id"]}/cloud-mapping.md`. Verify current names.

## Azure mapping

{res["azure"]} See `patterns/{w["id"]}/cloud-mapping.md`. Verify current names.

## Production checklist

Use the [Production Readiness Checklist](/production-readiness-checklist/).

## Next week

Continue to [{next_label}]({next_link}).

## Further reading

{refs_md}

## Disclaimer

Views and examples are my own, for learning purposes, and do not represent my employer.
"""
    path.write_text(body, encoding="utf-8")


def write_carousel(path: Path, w: dict, hook: dict) -> None:
    body = f"""# Carousel — {w["week"]}

1. Problem on the Acme desk: {textwrap.shorten(hook["acme"], width=90, placeholder="…")}
2. Pattern: {w["pattern"]}
3. Decision: {textwrap.shorten(hook["decision"], width=90, placeholder="…")}
4. Failure mode to design against: {hook["failure"]}
5. AWS / Azure: see cloud-mapping.md
6. Try it: patterns/{w["id"]}/code
7. Next lesson on the course map
"""
    path.write_text(body, encoding="utf-8")


def write_linkedin(path: Path, w: dict, hook: dict) -> None:
    body = f"""# LinkedIn — {w["week"]}

## Post A (pattern)

Hook: {hook["hook"]}

- {hook["decision"]}
- Acme: {hook["acme"]}
- Failure mode: {hook["failure"]}
- Diagram: patterns/{w["id"]}/diagram.mmd

CTA: full lesson on the blog (link in first comment).

## Post B (opinion)

Most teams adopt {w["pattern"]} before they can attribute failures per step. Measure the failure mode first, then widen permissions.
"""
    path.write_text(body, encoding="utf-8")


def main() -> None:
    cal = json.loads(CALENDAR.read_text(encoding="utf-8"))
    weeks = [x for x in cal["weeks"] if "w08" <= x["week"] <= "w26"]
    for i, w in enumerate(weeks):
        wid = w["id"]
        hook = WEEK_HOOKS[wid]
        narrative = WEEK_NARRATIVE[wid]
        res = RESEARCH[wid]
        root = ROOT / "patterns" / wid
        next_link, next_label = next_href(weeks, i)
        pub = pub_date_for_index(i)
        write_adr(root / "adr.md", w, hook, res)
        write_cloud(root / "cloud-mapping.md", w, res)
        write_brief(root / "brief.md", w, hook, res)
        write_diagram_flows(root / "diagram-flows.md", w, hook)
        write_blog(root / "blog.md", w, hook, narrative, res, pub, next_link, next_label)
        write_carousel(root / "carousel.md", w, hook)
        write_linkedin(root / "linkedin.md", w, hook)
        diagram = DIAGRAMS.get(
            wid,
            f"""flowchart LR
  User[User] --> Pattern["{w["pattern"]}"]
  Pattern --> Tools[Tools]
  Tools --> Reply[Reply]
""",
        )
        (root / "diagram.mmd").write_text(diagram.strip() + "\n", encoding="utf-8")
        print("exhaustive", wid)

    progress = ROOT / "content" / "publish-progress.json"
    progress.write_text(
        json.dumps(
            {
                "last_published_week": "w26",
                "last_merged_to_main_week": "w26",
                "notes": "Automation targets the week AFTER last_published_week.",
            },
            indent=2,
        )
        + "\n",
        encoding="utf-8",
    )
    print("updated publish-progress.json -> w26")


if __name__ == "__main__":
    main()