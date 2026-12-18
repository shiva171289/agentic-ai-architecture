"""Mock LLM for the w29 least-privilege-tools sample.

No API keys. The model proposes a tool call; it never decides permission.
The enforcement layer (policy decision point) decides.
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
    """A hijacked agent keeps proposing calls its role cannot reach.

    The point of least-privilege tools: the model's proposal is untrusted, and
    the permission decision happens outside the model.
    """

    def __init__(self, proposed_tool: str = "get_order_status") -> None:
        self.proposed_tool = proposed_tool

    def complete(self, system: str, user: str) -> LLMResponse:
        return LLMResponse(
            text=f"Proposing tool call: {self.proposed_tool}",
            tool_call=self.proposed_tool,
        )
