from core.plan_execute import (
    approve_plan,
    default_executors,
    execute_plan,
    replacement_parts_plan,
)


def test_requires_approval():
    plan = replacement_parts_plan()
    trace = execute_plan(plan, context={}, executors=default_executors())
    assert trace.completed == []
    assert "not approved" in trace.output.lower()


def test_runs_full_replacement_flow():
    plan = approve_plan(replacement_parts_plan())
    ctx = {"order_id": "ORD-2044", "item": "motor", "sku": "MOTOR-42"}
    trace = execute_plan(plan, context=ctx, executors=default_executors())
    assert trace.completed == ["verify_warranty", "check_inventory", "create_shipment"]
    assert not trace.drift
    assert "Shipment" in trace.output