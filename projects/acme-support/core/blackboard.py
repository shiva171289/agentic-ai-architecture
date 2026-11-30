"""w18 — Shared blackboard for refund investigations."""

from __future__ import annotations

from dataclasses import dataclass, field


@dataclass
class BlackboardEntry:
    case_id: str
    evidence: list[str] = field(default_factory=list)
    hypothesis: str = ""
    status: str = "open"


class Blackboard:
    def __init__(self) -> None:
        self._cases: dict[str, BlackboardEntry] = {}

    def get_or_create(self, case_id: str) -> BlackboardEntry:
        if case_id not in self._cases:
            self._cases[case_id] = BlackboardEntry(case_id=case_id)
        return self._cases[case_id]

    def append_evidence(self, case_id: str, item: str) -> BlackboardEntry:
        entry = self.get_or_create(case_id)
        entry.evidence.append(item)
        return entry