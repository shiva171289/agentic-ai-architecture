"""AWS stub — per-agent principal + keyless workload-identity federation.

The identity is outside the model: a distinct principal per agent, a short-lived
credential minted by federation (no static key in config), and an audit actor on
every call.
"""

from core.llm import LLM, LLMResponse
from core.pattern import AgentPrincipal, Credential


class BedrockLLM(LLM):
    def complete(self, system: str, user: str) -> LLMResponse:
        raise NotImplementedError("Wire Bedrock per the w30 template")


class IamAgentPrincipal:
    """A distinct non-human principal per agent — not a shared execution role."""

    def __init__(self, principal_arn: str) -> None:
        self.principal_arn = principal_arn

    def assume(self, principal: AgentPrincipal) -> Credential:
        raise NotImplementedError("Wire the per-agent IAM role / principal")


class WorkloadIdentityFederation:
    """Keyless federation: exchange the workload identity for a short-lived token."""

    def __init__(self, workload_identity: str) -> None:
        self.workload_identity = workload_identity

    def exchange(self, principal: AgentPrincipal, audience: str) -> Credential:
        raise NotImplementedError("Wire STS AssumeRoleWithWebIdentity / token exchange")


class CloudTrailAudit:
    """Records which agent acted, on whose behalf, for each session."""

    def emit(self, actor: str, on_behalf_of: str, session: str, tool: str) -> None:
        raise NotImplementedError("Emit the CloudTrail audit actor for the call")
