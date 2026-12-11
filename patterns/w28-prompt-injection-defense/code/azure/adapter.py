"""Azure stub — Foundry content filters + APIM boundary policy."""

from core.llm import LLM, LLMResponse


class FoundryLLM(LLM):
    def complete(self, system: str, user: str) -> LLMResponse:
        raise NotImplementedError("Wire Foundry chat deployment with content filters")


class ApimPolicyGate:
    """Egress boundary: validate a proposed tool call before it executes."""

    def evaluate(self, tool_name: str, allowed: tuple[str, ...]) -> bool:
        raise NotImplementedError("Wire APIM policy / Foundry guardrail")
