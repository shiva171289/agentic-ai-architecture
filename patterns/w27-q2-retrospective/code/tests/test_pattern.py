from core.pattern import Agent, catalogue_fleet, default_fleet, run_pattern


def test_catalogue_lists_all_failure_modes():
    review = catalogue_fleet(default_fleet())
    assert "seam_drift" in review.failure_modes
    assert len(review.failure_modes) == 6


def test_metric_per_agent_covers_fleet():
    review = catalogue_fleet(default_fleet())
    metrics = review.metric_per_agent()
    assert metrics["Supervisor"] == "routing_error_rate"
    assert len(metrics) == 4


def test_unowned_agent_is_flagged():
    fleet = default_fleet() + [Agent("EphemeralWorker", "", "cost_usd")]
    assert "EphemeralWorker" in catalogue_fleet(fleet).unowned()


def test_induced_failure_is_from_catalogue():
    assert catalogue_fleet(default_fleet(), induce="seam_drift").induced_failure == "seam_drift"
    assert catalogue_fleet(default_fleet(), induce="nonsense").induced_failure is None


def test_run_pattern_produces_steps():
    r = run_pattern("Which metric catches the first regression?")
    assert r.steps
    assert "catalogue_fleet" in r.steps


def test_empty_question():
    r = run_pattern("  ")
    assert "Provide" in r.output
