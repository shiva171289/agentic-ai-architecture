"""w19 — Long-running case agent with checkpoints."""

from __future__ import annotations

from dataclasses import dataclass, field


@dataclass
class Checkpoint:
    case_id: str
    step_index: int
    payload: dict = field(default_factory=dict)


@dataclass
class CaseAgent:
    case_id: str
    checkpoints: list[Checkpoint] = field(default_factory=list)

    def checkpoint(self, step_index: int, payload: dict | None = None) -> Checkpoint:
        cp = Checkpoint(self.case_id, step_index, payload or {})
        self.checkpoints.append(cp)
        return cp

    def resume_from(self, step_index: int) -> int:
        for cp in reversed(self.checkpoints):
            if cp.step_index <= step_index:
                return cp.step_index
        return 0