"""w15–w16 — Supervisor routes to specialist workers."""

from __future__ import annotations

from dataclasses import dataclass
from typing import Callable

WorkerFn = Callable[[str], str]


@dataclass
class Worker:
    name: str
    handles: tuple[str, ...]
    fn: WorkerFn


@dataclass
class HierarchicalTeam:
    lead: str
    workers: list[Worker]


def route_ticket(text: str, workers: list[Worker]) -> str:
    low = text.lower()
    for w in workers:
        if any(token in low for token in w.handles):
            return w.fn(text)
    return workers[0].fn(text)


def policy_worker(request: str) -> str:
    return f"PolicyWorker: checked warranty/refund policy for: {request[:80]}"


def logistics_worker(request: str) -> str:
    return f"LogisticsWorker: shipment path for: {request[:80]}"


def default_workers() -> list[Worker]:
    return [
        Worker("policy", ("warranty", "refund", "policy"), policy_worker),
        Worker("logistics", ("ship", "delivery", "part", "motor"), logistics_worker),
    ]


def warranty_dispute_team() -> HierarchicalTeam:
    """w16 nested team under supervisor."""
    return HierarchicalTeam(
        lead="WarrantyDisputeLead",
        workers=[
            Worker("evidence", ("receipt", "photo"), lambda r: f"Evidence: {r[:40]}"),
            Worker("policy", ("warranty",), policy_worker),
        ],
    )


def run_supervisor(request: str) -> str:
    return route_ticket(request, default_workers())