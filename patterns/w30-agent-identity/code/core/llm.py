"""Mock LLM for the w30 agent-identity sample.

No API keys. The model proposes a tool call; it never carries the identity. The
credential issuer mints the caller's identity outside the model, and the audit
log records it.
"""

from dataclasses import dataclass


@dataclass
class LLMResponse:
    text: str
    tool_call: str | None = None


class LLM:
    def complete(self, system: str, user: str) -> LLMResponse:
        raise NotImplementedError


class MockLLM(LLM):
    """An agent proposes a call; the identity it runs as is not the model's to set.

    The point of agent identity: the model's proposal is untrusted, and the
    principal it acts as is minted outside the model and recorded in the audit
    log.
    """

    def __init__(self, proposed_tool: str = "get_order_status") -> None:
        self.proposed_tool = proposed_tool

    def complete(self, system: str, user: str) -> LLMResponse:
        return LLMResponse(
            text=f"Proposing tool call: {self.proposed_tool}",
            tool_call=self.proposed_tool,
        )
