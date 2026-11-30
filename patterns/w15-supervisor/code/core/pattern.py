"""Week w15 — supervisor_route."""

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
    steps.append("supervisor_route")
    conclusion = "A supervisor routes work to specialist workers with narrow prompts and tools."
    detail = f"{conclusion} Scenario: {text[:100]}"
    return RunResult(detail, steps)
