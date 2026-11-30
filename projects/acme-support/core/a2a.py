"""w20 — Typed agent-to-agent messages."""

from __future__ import annotations

from dataclasses import dataclass
from typing import Literal


@dataclass(frozen=True)
class RequestParts:
    order_id: str
    sku: str
    correlation_id: str


@dataclass(frozen=True)
class PartsQuote:
    sku: str
    available: bool
    eta_days: int
    correlation_id: str


def handle_request(msg: RequestParts, inventory: dict[str, int]) -> PartsQuote:
    qty = inventory.get(msg.sku, 0)
    return PartsQuote(
        sku=msg.sku,
        available=qty > 0,
        eta_days=0 if qty > 0 else 14,
        correlation_id=msg.correlation_id,
    )