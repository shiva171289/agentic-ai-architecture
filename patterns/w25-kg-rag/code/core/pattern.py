"""Week w25 — kg_retrieve."""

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
    steps.append("kg_retrieve")
    conclusion = "Knowledge-graph RAG traverses product–symptom–policy edges before generation."
    detail = f"{conclusion} Scenario: {text[:100]}"
    return RunResult(detail, steps)
