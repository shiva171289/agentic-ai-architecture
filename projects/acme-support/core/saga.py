"""w22 — Saga with compensating steps."""

from __future__ import annotations

from dataclasses import dataclass, field
from typing import Callable

StepFn = Callable[[], None]
CompFn = Callable[[], None]


@dataclass
class SagaStep:
    name: str
    forward: StepFn
    compensate: CompFn


@dataclass
class SagaRun:
    completed: list[str] = field(default_factory=list)
    compensated: list[str] = field(default_factory=list)
    failed: str | None = None


def run_saga(steps: list[SagaStep]) -> SagaRun:
    run = SagaRun()
    for step in steps:
        try:
            step.forward()
            run.completed.append(step.name)
        except Exception as exc:  # noqa: BLE001 — teaching saga
            run.failed = str(exc)
            for done in reversed(steps[: len(run.completed)]):
                done.compensate()
                run.compensated.append(done.name)
            break
    return run