from core.pattern import RunResult, build_plan, run_pattern


def test_replacement_plan_steps():
    plan = build_plan("Jordan needs a replacement motor under warranty")
    assert plan.steps == ["verify_warranty", "check_inventory", "create_shipment"]


def test_run_pattern_produces_steps():
    r = run_pattern("Customer needs replacement part for Widget Pro")
    assert "verify_warranty" in r.steps
    assert not r.drift


def test_empty_request():
    r = run_pattern("  ")
    assert "Provide" in r.output