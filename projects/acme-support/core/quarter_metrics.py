"""w14 — Summarize mock Q1 metrics for retrospective."""

from __future__ import annotations

from dataclasses import dataclass


@dataclass
class QuarterSummary:
    weeks_shipped: int
    tests_passing: int
    open_risks: list[str]

    def as_markdown(self) -> str:
        risks = "\n".join(f"- {r}" for r in self.open_risks)
        return (
            f"## Q1 summary\n\n"
            f"- Weeks on spine: {self.weeks_shipped}\n"
            f"- Tests passing: {self.tests_passing}\n"
            f"### Open risks\n{risks}\n"
        )


def q1_summary(*, tests: int = 0) -> QuarterSummary:
    return QuarterSummary(
        weeks_shipped=13,
        tests_passing=tests,
        open_risks=[
            "10× returns without supervisor (w15)",
            "No HITL for large refunds (w24)",
            "Search spam without retrieval gate (w12)",
        ],
    )