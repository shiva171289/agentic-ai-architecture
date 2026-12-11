#!/usr/bin/env python3
"""Generate lessons.json from objectives.json (run when extending the corpus)."""

from __future__ import annotations

import json
import re
from pathlib import Path

ROOT = Path(__file__).resolve().parent
LESSONS_PER_SKILL = 7
TOTAL_TARGET = 280

DOMAIN_DEFAULT_LINKS: dict[int, list] = {
    1: [
        {
            "title": "Building effective agents (workflows, routing, orchestrator–workers)",
            "url": "https://www.anthropic.com/engineering/building-effective-agents",
        },
        {
            "title": "Platform features overview (Managed Agents, tools, outcomes)",
            "url": "https://docs.anthropic.com/en/docs/build-with-claude/overview",
        },
        {
            "title": "Multiagent orchestration (subagents vs workflows)",
            "url": "https://docs.anthropic.com/en/docs/managed-agents/multiagent-orchestration",
        },
    ],
    2: [
        "https://docs.anthropic.com/en/docs/build-with-claude/prompt-engineering/overview",
        "https://docs.anthropic.com/en/docs/about-claude/models/overview",
        "https://docs.anthropic.com/en/docs/build-with-claude/prompt-caching",
    ],
    3: [
        "https://docs.anthropic.com/en/docs/build-with-claude/tool-use",
        "https://modelcontextprotocol.io/",
        "https://github.com/anthropics/anthropic-cookbook",
    ],
    4: [
        "https://github.com/anthropics/anthropic-cookbook",
        "https://docs.anthropic.com/en/docs/build-with-claude/prompt-caching",
    ],
    5: [
        "https://www.anthropic.com/news/responsible-scaling-policy",
        "https://docs.anthropic.com/en/docs/build-with-claude/tool-use",
    ],
    6: [
        "https://docs.anthropic.com/en/docs/intro",
        "https://academy.claude.com/courses",
    ],
    7: [
        "https://docs.anthropic.com/en/docs/claude-code/overview",
        "https://docs.anthropic.com/en/docs/claude-code/sdk",
    ],
}

VARIANTS = [
    (
        "Foundations",
        "core concept",
        "CCAR-P items test whether you can explain {skill} in production terms, not buzzwords.",
        "A team wires Claude into an existing service mesh. You document where {skill} applies in the request path, which component owns the decision, and what telemetry proves it worked.",
        "Teams skip {skill} when rushing pilots; exam scenarios punish optimistic assumptions.",
        "Sketch one box for Claude, one for humans, and label accountability for outcomes tied to {skill}.",
    ),
    (
        "Exam lens",
        "scenario reasoning",
        "Scenario items pair a constraint (residency, SLA, cost, risk) with a partial design. You must pick the option that satisfies the binding constraint.",
        "Given a workload where {skill} is the stated pain, compare two designs and name which fails first under load or misuse.",
        "Do not choose answers that claim zero trade-offs; the professional exam rewards explicit trade-off language.",
        "Read a scenario and list: binding constraint, rejected options, residual risk.",
    ),
    (
        "Architecture pattern",
        "reference shape",
        "Architect questions expect you to map business language to pattern names (workflow, agentic, Skills, RAG, supervisor).",
        "Reference flow: ingress → policy/orchestrator → Claude with tools/MCP → human gate on irreversible steps → audit sink. Highlight how {skill} changes control flow.",
        "Over-decomposing into subagents without observability is a common wrong answer.",
        "Draw the smallest diagram that still shows delegation boundaries for {skill}.",
    ),
    (
        "Trade-offs",
        "decision framework",
        "Professional items weigh efficiency, transformation, productivity, solution cost, and SLA together.",
        "When {skill} conflicts with cost or latency, state the quality floor you will not violate and the metric that guards it.",
        "Optimizing only for token cost while accuracy collapses is a trap in Domain 4 items.",
        "Write one sentence justifying your choice using a business pillar, not model enthusiasm.",
    ),
    (
        "Failure modes",
        "what breaks first",
        "Production debugging items ask you to read traces and pick root cause among prompt, retrieval, tool, subagent, and model mismatch.",
        "For {skill}, list two early warning signals (metric or log line) and the runbook step that contains blast radius.",
        "Blaming the model when tools lack idempotency is a frequent integration miss.",
        "From a trace snippet, circle the first component that violated {skill}.",
    ),
    (
        "Cross-domain link",
        "connections",
        "Domains are weighted separately but scenarios blend them—design choices in Domain 1 change integration risk in Domain 3.",
        "Relate {skill} to at least one objective in governance and one in evaluation so releases stay gated.",
        "Shipping without eval coverage for the path {skill} protects is a governance gap.",
        "Name one metric and one guardrail that jointly cover {skill}.",
    ),
    (
        "Rapid review",
        "checklist",
        "Use this card the day before mocks: can you teach {skill} to a senior engineer in three minutes?",
        "Checklist: requirement → pattern → surface/runtime → tools/MCP scope → eval metric → guardrail → handoff owner.",
        "Memorizing product names without custody/latency implications fails deployment-surface questions.",
        "Recite the checklist aloud without notes.",
    ),
]

CAPSTONE = [
    {
        "topic_slug": "capstone-sample1-residency",
        "title": "Capstone: residency vs feature velocity",
        "domain": 1,
        "domain_title": "Solution Design and Architecture",
        "concept": "Sample exam 1: customer data must stay in the firm's cloud boundary with existing attestations while teams want newest Claude features and hosted agent runtime.",
        "why_cert": "Binding residency eliminates first-party API designs that move inputs outside the boundary; marketplace surfaces satisfy residency but impose feature lag and self-owned session state.",
        "architecture_example": "Choose cloud marketplace Claude + customer-managed agent loop; document feature lag acceptance and who operates session persistence.",
        "pitfalls": "Answer D (all requirements met with no trade-off) is intentionally wrong on the real exam style.",
        "links": ["https://docs.aws.amazon.com/bedrock/latest/userguide/model-parameters-anthropic-claude-messages.html"],
        "follow_ups": ["Deployment Surface and Agent Runtime Selection"],
    },
    {
        "topic_slug": "capstone-sample2-idempotency",
        "title": "Capstone: retries and side-effecting tools",
        "domain": 3,
        "domain_title": "Integration",
        "concept": "Sample exam 2: client timeouts after payments tool succeeded → duplicate reimbursements under naive retry.",
        "why_cert": "Side-effecting tools need idempotency keys, not longer timeouts or prompt reminders alone.",
        "architecture_example": "Payments adapter stores idempotency key per business action; retries return original receipt when key repeats.",
        "code_sample": "# client sends Idempotency-Key header per expense_id\n# server: if key seen, return stored result",
        "pitfalls": "Batching surges does not fix synchronous duplicate semantics.",
        "links": ["https://docs.anthropic.com/en/docs/build-with-claude/tool-use"],
        "follow_ups": ["Production Reliability Controls"],
    },
    {
        "topic_slug": "capstone-sample3-hitl",
        "title": "Capstone: human gates by reversibility",
        "domain": 5,
        "domain_title": "Governance, Safety, and Risk Management",
        "concept": "Sample exam 3: gate before every tool call → hours of delay; billing change is irreversible.",
        "why_cert": "Place deterministic pre-execution approval only on irreversible financial effects; rely on audit for reversible contact updates.",
        "architecture_example": "Gate on billing plan change only; email constrained to on-file address; contact edits reversible via ops.",
        "pitfalls": "Confidence-threshold gates are not reliable for irreversible actions.",
        "links": ["https://www.anthropic.com/news/responsible-scaling-policy"],
        "follow_ups": ["Human-in-the-Loop Checkpoints"],
    },
    {
        "topic_slug": "capstone-mock-domain-rotation",
        "title": "Capstone: weighted domain drill",
        "domain": 4,
        "domain_title": "Evaluation, Testing, and Optimization",
        "concept": "Integration (21%) and Solution Design (18%) dominate item draws; Evaluation (17%) and Governance (16%) close the loop on releases.",
        "why_cert": "Your score report shows percent-correct per domain—use it to schedule review, not to infer pass/fail alone.",
        "architecture_example": "Weekly rotation: Mon D3 integration failures, Tue D1 patterns, Wed D4 eval gaps, Thu D5 misuse paths, Fri mixed scenarios.",
        "pitfalls": "Studying only prompting while neglecting tool idempotency and eval coverage under-prep for half the exam.",
        "links": ["https://academy.claude.com/courses"],
        "follow_ups": ["All domains Section 5 objectives"],
    },
    {
        "topic_slug": "capstone-artifact-reading",
        "title": "Capstone: reading exam artifacts",
        "domain": 6,
        "domain_title": "Stakeholder Communication and Lifecycle",
        "concept": "Items present logs, configs, ADRs, and diagrams—you reason from artifacts, not from memory of blog posts.",
        "why_cert": "Practice reviewing others' architecture diagrams and traces quickly; time limit is 120 minutes for 70 items.",
        "architecture_example": "Build a personal drill folder: redacted traces, tool manifests, system prompts, eval dashboards.",
        "pitfalls": "Skipping the brief scenario stem to jump to answers wastes time on multi-select items.",
        "links": ["https://docs.anthropic.com/en/docs/intro"],
        "follow_ups": ["Architecture Decision Records"],
    },
    {
        "topic_slug": "capstone-dev-productivity",
        "title": "Capstone: safe Claude Code rollout",
        "domain": 7,
        "domain_title": "Developer Productivity and Operational Enablement",
        "concept": "Package proven Claude Code workflows with managed settings, hooks, and marketplace controls before wide unattended use.",
        "why_cert": "Domain 7 is smaller but tests permission modes, CI headless use, and accountability for AI-generated code.",
        "architecture_example": "Central security publishes allowed MCP servers; teams ship skills via internal marketplace; code review rules unchanged.",
        "pitfalls": "bypassPermissions for convenience in CI without sandboxing is an exam trap.",
        "links": ["https://docs.anthropic.com/en/docs/claude-code/overview"],
        "follow_ups": ["Agent SDK and Claude Code Configuration"],
    },
    {
        "topic_slug": "capstone-final-readiness",
        "title": "Capstone: exam day readiness",
        "domain": 1,
        "domain_title": "Solution Design and Architecture",
        "concept": "CCAR-P: 70 items, 60 scored, 120 minutes, pass 720/1000, proctored via Pearson; foundations knowledge assumed.",
        "why_cert": "This Telegram track complements hands-on production work and Academy study—it does not replace them.",
        "architecture_example": "Day-before: sleep, ID matches registration, workspace clear, review blueprint weights, one timed practice block.",
        "pitfalls": "Unscored items are indistinguishable—answer every item.",
        "links": ["https://academy.claude.com/courses", "https://docs.anthropic.com/en/docs/intro"],
        "follow_ups": ["Schedule exam when three+ domains feel solid in practice"],
    },
]


def slugify(text: str) -> str:
    s = text.lower()
    s = re.sub(r"[^a-z0-9]+", "-", s).strip("-")
    return s[:80]


def week_for(seq: int) -> int:
    return min(8, (seq - 1) // 35 + 1)


def load_enrichments() -> dict:
    path = ROOT / "lesson_enrichments.json"
    if not path.is_file():
        return {}
    raw = json.loads(path.read_text(encoding="utf-8"))
    return raw if isinstance(raw, dict) else {}


def apply_skill_enrichment(
    lesson: dict,
    *,
    objective_id: str,
    variant_label: str,
    enrichments: dict,
) -> None:
    block = enrichments.get(objective_id)
    if not isinstance(block, dict):
        return
    variants = block.get("variants") or {}
    patch = variants.get(variant_label)
    if not isinstance(patch, dict):
        return
    for key in (
        "concept",
        "why_cert",
        "architecture_example",
        "pitfalls",
        "exercise",
        "anthropic_docs",
        "links",
        "follow_ups",
        "code_sample",
    ):
        if key in patch and patch[key] is not None:
            lesson[key] = patch[key]


def main() -> None:
    objectives = json.loads((ROOT / "objectives.json").read_text(encoding="utf-8"))
    enrichments = load_enrichments()
    lessons: list[dict] = []
    seq = 1
    for obj in objectives:
        skill = obj["skill_title"]
        summary = obj["skill_summary"]
        base_slug = obj["id"]
        prereq: list[str] = []
        for label, _kind, why, arch, pitfalls, exercise in VARIANTS:
            slug = f"{base_slug}-{slugify(label)}"
            title = f"{skill}: {label}"
            concept = (
                f"{summary} This card focuses on {label.lower()}: "
                f"how {skill} shows up when designing Claude systems."
            )
            why_cert = why.format(skill=skill)
            architecture_example = arch.format(skill=skill)
            pitfall_text = pitfalls.format(skill=skill)
            row = {
                "sequence_order": seq,
                "topic_slug": slug,
                "domain": obj["domain"],
                "domain_title": obj["domain_title"],
                "week_number": week_for(seq),
                "title": title,
                "concept": concept,
                "why_cert": why_cert,
                "architecture_example": architecture_example,
                "code_sample": None,
                "pitfalls": pitfall_text,
                "links": DOMAIN_DEFAULT_LINKS.get(obj["domain"], []),
                "follow_ups": [skill],
                "exercise": exercise.format(skill=skill),
                "prerequisite_slugs": list(prereq),
                "anthropic_docs": None,
            }
            apply_skill_enrichment(
                row,
                objective_id=obj["id"],
                variant_label=label,
                enrichments=enrichments,
            )
            lessons.append(row)
            prereq = [slug]
            seq += 1

    for cap in CAPSTONE:
        cap = dict(cap)
        cap["sequence_order"] = seq
        cap["week_number"] = 8
        cap.setdefault("code_sample", None)
        cap.setdefault("prerequisite_slugs", [])
        cap.setdefault("exercise", "Walk through the sample rationale without peeking at the answer key.")
        lessons.append(cap)
        seq += 1

    if len(lessons) != TOTAL_TARGET:
        raise SystemExit(f"Expected {TOTAL_TARGET} lessons, got {len(lessons)}")

    out = ROOT / "lessons.json"
    out.write_text(json.dumps(lessons, indent=2, ensure_ascii=False) + "\n", encoding="utf-8")
    print(f"Wrote {len(lessons)} lessons to {out}")


if __name__ == "__main__":
    main()