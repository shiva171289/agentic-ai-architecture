from core.pattern import run_pattern


def test_run_pattern_produces_steps():
    r = run_pattern("Customer ORD-1001 warranty replacement motor")
    assert r.steps
    assert "parse_request" in r.steps


def test_empty_request():
    r = run_pattern("  ")
    assert "Provide" in r.output
