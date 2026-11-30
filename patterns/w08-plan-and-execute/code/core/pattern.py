"""Plan-and-execute: planner checklist, executor runs only approved steps."""

from __future__ import annotations

from dataclasses import dataclass, field


@dataclass
class Plan:
    steps: list[str]
    approved: bool = False


@dataclass
class RunResult:
    output: str
    steps: list[str] = field(default_factory=list)
    drift: bool = False


def build_plan(request: str) -> Plan:
    text = request.lower()
    if "replacement" in text or "motor" in text or "part" in text:
        return Plan(
            steps=["verify_warranty", "check_inventory", "create_shipment"],
        )
    return Plan(steps=["lookup_policy", "draft_reply"])


def execute_plan(plan: Plan, request: str) -> RunResult:
    if not plan.approved:
        return RunResult("Plan awaiting approval.", [])

    out_steps: list[str] = []
    last = ""
    for step in plan.steps:
        out_steps.append(step)
        last = f"{step}: ok for {request[:60]}"
    return RunResult(last, out_steps)


def run_pattern(input_text: str) -> RunResult:
    text = input_text.strip()
    if not text:
        return RunResult("Provide a support request.", [])

    plan = build_plan(text)
    plan.approved = True
    result = execute_plan(plan, text)
    return result