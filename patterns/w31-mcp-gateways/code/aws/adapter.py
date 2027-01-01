"""AWS stub — one identity-aware MCP gateway in front of the MCP servers.

Every agent and person reaches every tool through the gateway. The gateway
resolves the caller's principal, applies tool-level policy outside the agent's
code, and emits the audit record. The agent stays a caller.
"""

from core.llm import LLM, LLMResponse
from core.pattern import Decision, ToolCall


class BedrockLLM(LLM):
    def complete(self, system: str, user: str) -> LLMResponse:
        raise NotImplementedError("Wire Bedrock per the w31 template")


class AgentCoreGateway:
    """A shared, identity-aware MCP gateway fronting the Acme servers."""

    def __init__(self, gateway_id: str) -> None:
        self.gateway_id = gateway_id

    def authorize(self, principal: str, call: ToolCall) -> Decision:
        raise NotImplementedError(
            "Wire tool-level policy at the gateway, outside the agent's code "
            "(cf. AgentCore Policy / Dogwood)"
        )


class ClientCredentialsIdentity:
    """Mint a short-lived, revocable machine identity for an unattended agent.

    OAuth 2.0 client-credentials exchange at the gateway — no static tool key in
    agent config.
    """

    def __init__(self, token_endpoint: str) -> None:
        self.token_endpoint = token_endpoint

    def mint(self, principal: str, audience: str) -> str:
        raise NotImplementedError("Wire the client-credentials exchange for the caller")


class CloudTrailGatewayAudit:
    """Emit the gateway audit record: caller, tool, decision, session."""

    def emit(self, decision: Decision, on_behalf_of: str, session: str) -> None:
        raise NotImplementedError("Emit the gateway audit record to CloudTrail")
