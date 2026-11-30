"""w17 — Handoff envelope for human tier-2."""

from __future__ import annotations

from dataclasses import dataclass, field


@dataclass
class HandoffEnvelope:
    customer_id: str
    thread_summary: str
    open_actions: list[str] = field(default_factory=list)
    trace_ref: str = ""

    def to_dict(self) -> dict:
        return {
            "customer_id": self.customer_id,
            "thread_summary": self.thread_summary,
            "open_actions": self.open_actions,
            "trace_ref": self.trace_ref,
        }


def build_handoff(
    *,
    customer_id: str,
    summary: str,
    actions: list[str] | None = None,
    trace_ref: str = "trace-8842",
) -> HandoffEnvelope:
    return HandoffEnvelope(
        customer_id=customer_id,
        thread_summary=summary,
        open_actions=actions or ["review anger score", "approve refund draft"],
        trace_ref=trace_ref,
    )