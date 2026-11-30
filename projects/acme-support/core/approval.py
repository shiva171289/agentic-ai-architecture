"""w24 — Human-in-the-loop approval queue."""

from __future__ import annotations

from dataclasses import dataclass, field
from typing import Literal

Decision = Literal["pending", "approved", "denied"]


@dataclass
class ApprovalRequest:
    request_id: str
    amount_usd: float
    payload: dict
    status: Decision = "pending"


@dataclass
class ApprovalQueue:
    threshold_usd: float = 500.0
    items: list[ApprovalRequest] = field(default_factory=list)

    def submit(self, request_id: str, amount_usd: float, payload: dict) -> ApprovalRequest | None:
        if amount_usd < self.threshold_usd:
            return None
        item = ApprovalRequest(request_id, amount_usd, payload)
        self.items.append(item)
        return item

    def decide(self, request_id: str, status: Decision) -> bool:
        for item in self.items:
            if item.request_id == request_id:
                item.status = status
                return True
        return False