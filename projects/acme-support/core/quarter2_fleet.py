"""w27 — Q2 retrospective: fleet failure-mode catalogue for Acme v2.

A design artefact, not a new control-flow pattern: enumerate the v2 fleet, name
one metric per agent, list the failure-mode catalogue, and pick one induced
failure for the Q3 game day.
"""

from __future__ import annotations

from dataclasses import dataclass, field

FAILURE_MODES: dict[str, str] = {
    "unowned_agents": "An agent with no owner and no metric — the primary failure mode at scale.",
    "seam_drift": "A specialist returns a plausible-but-wrong result, or a resumed case validates a checkpoint against a schema that moved.",
    "cost_runaway": "Cost compounds per step; a runaway loop is a runaway bill invisible to a quality-only review.",
    "shared_state_poisoning": "One bad write to the blackboard or knowledge graph becomes a fleet-wide blast radius.",
    "guardrail_bypass": "Per-agent guardrails are the anti-pattern; enforce controls at the boundary.",
    "silent_quality_drop": "Mock drills pass and production traffic exposes a missing branch.",
}


@dataclass(frozen=True)
class FleetAgent:
    name: str
    owner: str
    metric: str
    shipped: str


@dataclass
class FleetCatalogue:
    agents: list[FleetAgent]
    failure_modes: dict[str, str] = field(default_factory=dict)
    induced: str = "seam_drift"

    def unowned(self) -> list[str]:
        return [a.name for a in self.agents if not a.owner.strip()]

    def metric_per_agent(self) -> dict[str, str]:
        return {a.name: a.metric for a in self.agents}

    def as_markdown(self) -> str:
        rows = "\n".join(
            f"| {a.name} | {a.owner} | {a.metric} | {a.shipped} |" for a in self.agents
        )
        modes = "\n".join(f"- **{k}** — {v}" for k, v in self.failure_modes.items())
        return (
            "## Acme v2 fleet catalogue\n\n"
            "| Agent | Owner | Metric | Shipped |\n|---|---|---|---|\n"
            f"{rows}\n\n### Failure-mode catalogue\n{modes}\n\n"
            f"### Induced failure (game day)\n- {self.induced}\n"
        )


def acme_v2_fleet() -> list[FleetAgent]:
    """The Acme v2 agents, one owner and one metric each."""
    return [
        FleetAgent("Supervisor", "platform", "routing_error_rate", "w15"),
        FleetAgent("Policy", "support-policy", "policy_violation_rate", "w15"),
        FleetAgent("Logistics", "ops", "handoff_latency_p95", "w16"),
        FleetAgent("DisputeTeam", "support-tier2", "escalation_precision", "w16"),
        FleetAgent("CaseAgent", "platform", "checkpoint_resume_errors", "w19"),
        FleetAgent("Saga", "ops", "compensation_rate", "w22"),
        FleetAgent("KnowledgeGraph", "data", "retrieval_precision", "w25"),
    ]


def build_catalogue(*, induce: str = "seam_drift") -> FleetCatalogue:
    """Build the Q2 fleet catalogue and pick one failure to induce."""
    return FleetCatalogue(
        agents=acme_v2_fleet(),
        failure_modes=dict(FAILURE_MODES),
        induced=induce if induce in FAILURE_MODES else "unowned_agents",
    )
