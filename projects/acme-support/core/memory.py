"""w13 — Thread memory: summary + bounded message window."""

from __future__ import annotations

from dataclasses import dataclass, field


@dataclass
class ThreadMemory:
    customer_id: str
    summary: str = ""
    messages: list[str] = field(default_factory=list)
    max_messages: int = 6

    def add_turn(self, user: str, assistant: str) -> None:
        self.messages.append(f"U: {user}")
        self.messages.append(f"A: {assistant}")
        self._trim()

    def _trim(self) -> None:
        if len(self.messages) > self.max_messages:
            dropped = self.messages[:2]
            self.messages = self.messages[2:]
            self.summary = (self.summary + " " + " ".join(dropped))[:500]

    def context_block(self) -> str:
        parts = []
        if self.summary:
            parts.append(f"Summary: {self.summary}")
        parts.extend(self.messages[-4:])
        return "\n".join(parts)