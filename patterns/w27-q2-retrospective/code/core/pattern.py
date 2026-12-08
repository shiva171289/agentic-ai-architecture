"""Week w27 — Q2 retrospective: fleet failure-mode catalogue."""

from __future__ import annotations

from dataclasses import dataclass, field

FAILURE_MODES = (
    "unowned_agents",
    "seam_drift",
    "cost_runaway",
    "shared_state_poisoning",
    "guardrail_bypass",
    "silent_quality_drop",
)


@dataclass(frozen=True)
class Agent:
    name: str
    owner: str
    metric: str


@dataclass
class FleetReview:
    agents: list[Agent]
    failure_modes: list[str] = field(default_factory=list)
    induced_failure: str | None = None

    def unowned(self) -> list[str]:
        return [a.name for a in self.agents if not a.owner.strip()]

    def metric_per_agent(self) -> dict[str, str]:
        return {a.name: a.metric for a in self.agents}

    def as_markdown(self) -> str:
        rows = "\n".join(
            f"| {a.name} | {a.owner or '(unowned)'} | {a.metric} |" for a in self.agents
        )
        modes = "\n".join(f"- {m}" for m in self.failure_modes)
        return (
            "## Q2 fleet review\n\n"
            "| Agent | Owner | Metric |\n|---|---|---|\n"
            f"{rows}\n\n### Failure-mode catalogue\n{modes}\n\n"
            f"### Induced failure (game day)\n- {self.induced_failure or 'none'}\n"
        )


@dataclass
class RunResult:
    output: str
    steps: list[str] = field(default_factory=list)


def default_fleet() -> list[Agent]:
    """The Acme v2 agent fleet and one metric per agent."""
    return [
        Agent("Supervisor", "platform", "routing_error_rate"),
        Agent("Policy", "support-policy", "policy_violation_rate"),
        Agent("Logistics", "ops", "handoff_latency_p95"),
        Agent("Dispute", "support-tier2", "escalation_precision"),
    ]


def catalogue_fleet(agents: list[Agent], *, induce: str = "seam_drift") -> FleetReview:
    """Build a failure-mode catalogue and pick one failure to induce."""
    review = FleetReview(agents=list(agents), failure_modes=list(FAILURE_MODES))
    review.induced_failure = induce if induce in FAILURE_MODES else None
    return review


def run_pattern(input_text: str) -> RunResult:
    text = input_text.strip()
    steps: list[str] = []
    if not text:
        return RunResult("Provide a fleet question for the Q2 retrospective.", steps)

    steps.append("parse_question")
    review = catalogue_fleet(default_fleet())
    steps.append("catalogue_fleet")
    unowned = review.unowned()
    note = "all agents owned" if not unowned else f"unowned: {', '.join(unowned)}"
    steps.append("induce_failure")
    detail = (
        f"Q2 retrospective over {len(review.agents)} agents ({note}). "
        f"Induced failure: {review.induced_failure}. Question: {text[:100]}"
    )
    return RunResult(detail, steps)
