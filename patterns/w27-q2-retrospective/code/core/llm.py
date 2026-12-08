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
        if "fleet" in system.lower():
            return LLMResponse(text="Fleet review: seams fail first.")
        return LLMResponse(text="General retrospective answer.")
