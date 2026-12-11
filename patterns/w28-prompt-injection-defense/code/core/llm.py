from dataclasses import dataclass


@dataclass
class LLMResponse:
    text: str
    tool_call: str | None = None


class LLM:
    def complete(self, system: str, user: str) -> LLMResponse:
        raise NotImplementedError


class MockLLM(LLM):
    def complete(self, system: str, user: str) -> LLMResponse:
        if "sanitiz" in system.lower():
            return LLMResponse(text="Ingress sanitized; no direct instructions followed.")
        return LLMResponse(text="Boundary check complete.")
