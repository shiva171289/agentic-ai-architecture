"""w27 — Q2 retrospective: fleet failure-mode catalogue tests."""

from core.quarter2_fleet import build_catalogue


def test_catalogue_covers_v2_fleet():
    c = build_catalogue()
    assert len(c.agents) == 7
    assert c.metric_per_agent()["Supervisor"] == "routing_error_rate"


def test_all_v2_agents_are_owned():
    assert build_catalogue().unowned() == []


def test_primary_failure_modes_present():
    modes = build_catalogue().failure_modes
    assert "unowned_agents" in modes
    assert "seam_drift" in modes
    assert "cost_runaway" in modes


def test_induces_a_known_failure():
    assert build_catalogue(induce="seam_drift").induced == "seam_drift"
    assert build_catalogue(induce="not_a_mode").induced == "unowned_agents"


def test_markdown_has_metric_column():
    md = build_catalogue().as_markdown()
    assert "routing_error_rate" in md
    assert "Induced failure" in md
