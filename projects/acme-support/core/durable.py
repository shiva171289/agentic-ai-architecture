"""w23 — Durable saga cursor storage."""

from __future__ import annotations

from dataclasses import dataclass


@dataclass
class SagaCursor:
    saga_id: str
    step_index: int


class DurableStore:
    def __init__(self) -> None:
        self._cursors: dict[str, SagaCursor] = {}

    def save(self, cursor: SagaCursor) -> None:
        self._cursors[cursor.saga_id] = cursor

    def load(self, saga_id: str) -> SagaCursor | None:
        return self._cursors.get(saga_id)