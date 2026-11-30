"""Week w09 — choose_agent_or_workflow."""

from __future__ import annotations

from dataclasses import dataclass, field


@dataclass
class RunResult:
    output: str
    steps: list[str] = field(default_factory=list)


def run_pattern(input_text: str) -> RunResult:
    text = input_text.strip()
    steps: list[str] = []
    if not text:
        return RunResult("Provide a support request.", steps)

    steps.append("parse_request")
    steps.append("choose_agent_or_workflow")
    conclusion = "Not every ticket needs an agent. Score the request and pick workflow or agent up front."
    detail = f"{conclusion} Scenario: {text[:100]}"
    return RunResult(detail, steps)
