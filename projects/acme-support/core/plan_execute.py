"""w08 — Plan-and-execute: approved checklist before side effects.

Jordan needs a replacement motor. The planner emits a fixed step list; the
executor may only run steps present on the approved plan.
"""

from __future__ import annotations

from dataclasses import dataclass, field
from typing import Callable

PlanStep = str
Executor = Callable[[str, dict], str]


@dataclass
class Plan:
    """Human- or model-generated checklist."""

    steps: list[PlanStep]
    approved: bool = False


@dataclass
class ExecutionTrace:
    plan: Plan
    completed: list[str] = field(default_factory=list)
    output: str = ""
    drift: bool = False


def approve_plan(plan: Plan) -> Plan:
    plan.approved = True
    return plan


def execute_plan(
    plan: Plan,
    *,
  context: dict,
    executors: dict[str, Executor],
) -> ExecutionTrace:
    """Run each planned step in order. Refuse if plan is not approved."""
    trace = ExecutionTrace(plan=plan)
    if not plan.approved:
        trace.output = "Plan not approved."
        return trace

    for step in plan.steps:
        fn = executors.get(step)
        if fn is None:
            trace.drift = True
            trace.output = f"Unknown step {step!r} — plan drift."
            return trace
        trace.completed.append(step)
        trace.output = fn(step, context)

    return trace


def replacement_parts_plan() -> Plan:
    """Default Acme replacement-parts flow for demos."""
    return Plan(
        steps=["verify_warranty", "check_inventory", "create_shipment"],
        approved=False,
    )


def default_executors() -> dict[str, Executor]:
    def verify(_: str, ctx: dict) -> str:
        wid = ctx.get("warranty_id", "WR-100")
        return f"Warranty {wid} valid for {ctx.get('item', 'motor')}."

    def inventory(_: str, ctx: dict) -> str:
        sku = ctx.get("sku", "MOTOR-42")
        return f"SKU {sku} in stock at warehouse WEST."

    def ship(_: str, ctx: dict) -> str:
        return f"Shipment queued for order {ctx.get('order_id', 'ORD-1001')}."

    return {
        "verify_warranty": verify,
        "check_inventory": inventory,
        "create_shipment": ship,
    }