"""w21 — Event-driven ticket automations."""

from __future__ import annotations

from dataclasses import dataclass


@dataclass(frozen=True)
class TicketCreated:
    ticket_id: str
    severity: LiteralSeverity
    customer_id: str


LiteralSeverity = str  # "low" | "high"


class EventBus:
    def __init__(self) -> None:
        self._seen: set[str] = set()
        self.handled: list[str] = []

    def publish(self, event: TicketCreated, handler) -> bool:
        if event.ticket_id in self._seen:
            return False
        self._seen.add(event.ticket_id)
        self.handled.append(handler(event))
        return True