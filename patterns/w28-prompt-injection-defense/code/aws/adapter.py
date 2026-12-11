"""AWS stub — Bedrock Guardrails + AgentCore Gateway intent gate."""

from core.llm import LLM, LLMResponse


class BedrockLLM(LLM):
    def complete(self, system: str, user: str) -> LLMResponse:
        raise NotImplementedError("Wire Bedrock with Guardrails per the w28 template")


class AgentCoreGateway:
    """Egress boundary: validate a proposed tool call before it executes."""

    def evaluate(self, tool_name: str, allowed: tuple[str, ...]) -> bool:
        raise NotImplementedError("Wire AgentCore Gateway policy")
