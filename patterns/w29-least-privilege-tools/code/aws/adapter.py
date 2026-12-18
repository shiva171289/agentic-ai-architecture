"""AWS stub — per-agent IAM role + AgentCore Gateway / Policy enforcement.

The enforcement layer is outside the model: an IAM policy scopes the tool
surface, and the gateway decides before a tool call runs.
"""

from core.llm import LLM, LLMResponse
from core.pattern import Decision, PolicyDecisionPoint, ToolCall


class BedrockLLM(LLM):
    def complete(self, system: str, user: str) -> LLMResponse:
        raise NotImplementedError("Wire Bedrock per the w29 template")


class IamScopedRole:
    """A per-agent IAM role. Scope is the role's policy, not a prompt."""

    def __init__(self, role_arn: str) -> None:
        self.role_arn = role_arn

    def allows(self, tool: str) -> bool:
        raise NotImplementedError("Wire the IAM policy that binds the tool surface")


class AgentCoreGateway:
    """Gateway enforcement: authorize a proposed call at the resource layer."""

    def __init__(self, pdp: PolicyDecisionPoint) -> None:
        self.pdp = pdp

    def authorize(self, role: str, call: ToolCall) -> Decision:
        raise NotImplementedError("Wire AgentCore Gateway / AgentCore Policy")


class LakeFormationReadScope:
    """Per-user read scope so a broad grant cannot return every tenant's row."""

    def predicate(self, role: str) -> str:
        raise NotImplementedError("Wire Lake Formation table/column access")
