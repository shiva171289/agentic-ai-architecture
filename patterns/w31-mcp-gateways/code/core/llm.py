"""Mock LLM for the w31 MCP-gateway sample.

No API keys. The model proposes a tool call by name. It never holds the caller's
identity and never talks to an MCP server directly: the gateway is the only path,
and the gateway decides.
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
    """An agent proposes a call; whether it runs is not the model's to decide.

    The point of the gateway: the model's proposal is untrusted, and the
    allow/deny decision happens outside the agent's code, at the boundary.
    """

    def __init__(self, proposed_tool: str = "get_order_status") -> None:
        self.proposed_tool = proposed_tool

    def complete(self, system: str, user: str) -> LLMResponse:
        return LLMResponse(
            text=f"Proposing tool call: {self.proposed_tool}",
            tool_call=self.proposed_tool,
        )
