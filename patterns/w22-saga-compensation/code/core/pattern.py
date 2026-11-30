"""Week w22 — run_saga."""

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
    steps.append("run_saga")
    conclusion = "Sagas pair forward steps with compensating actions when a step fails."
    detail = f"{conclusion} Scenario: {text[:100]}"
    return RunResult(detail, steps)
