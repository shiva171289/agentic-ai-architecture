"""Azure stub — Entra managed identity per agent + APIM policy enforcement.

The scope is expressed as Azure RBAC role assignments and an APIM policy at the
boundary; the read scope is applied at the data layer.
"""

from core.llm import LLM, LLMResponse
from core.pattern import Decision, PolicyDecisionPoint, ToolCall


class FoundryLLM(LLM):
    def complete(self, system: str, user: str) -> LLMResponse:
        raise NotImplementedError("Wire Microsoft Foundry per the w29 template")


class EntraAssignedIdentity:
    """A per-agent managed identity with scoped role assignments."""

    def __init__(self, principal_id: str) -> None:
        self.principal_id = principal_id

    def role_assignments(self) -> tuple[str, ...]:
        raise NotImplementedError("Wire Azure RBAC role assignments for this identity")


class ApimPolicyGate:
    """APIM policy at the boundary: authorize a call before it runs."""

    def __init__(self, pdp: PolicyDecisionPoint) -> None:
        self.pdp = pdp

    def authorize(self, role: str, call: ToolCall) -> Decision:
        raise NotImplementedError("Wire the APIM policy / Azure Policy decision")


class KeyVaultCredential:
    """Short-lived, revocable credentials bound to the agent's own identity."""

    def issue(self, ttl_seconds: int) -> str:
        raise NotImplementedError("Wire a short-lived credential from Key Vault")
