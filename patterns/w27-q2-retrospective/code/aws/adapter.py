"""AWS stub — AgentCore fleet registry + per-agent cost visibility."""

from core.llm import LLM, LLMResponse


class BedrockLLM(LLM):
    def complete(self, system: str, user: str) -> LLMResponse:
        raise NotImplementedError("Wire Bedrock per fleet-review template")
