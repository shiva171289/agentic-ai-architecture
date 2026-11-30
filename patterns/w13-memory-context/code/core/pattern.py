"""Week w13 — update_memory."""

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
    steps.append("update_memory")
    conclusion = "Memory engineering is what you keep, what you forget, and what you summarize."
    detail = f"{conclusion} Scenario: {text[:100]}"
    return RunResult(detail, steps)
