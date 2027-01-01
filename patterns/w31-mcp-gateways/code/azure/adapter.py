"""Azure stub — one governed MCP entry in front of the MCP servers.

The API-management boundary resolves the caller's principal, applies per-tool
policy, keeps the write approval hook, and logs the decision. The agent stays a
caller.
"""

from core.llm import LLM, LLMResponse
from core.pattern import Decision, ToolCall


class FoundryLLM(LLM):
    def complete(self, system: str, user: str) -> LLMResponse:
        raise NotImplementedError("Wire Microsoft Foundry per the w31 template")


class ApimMcpGateway:
    """An APIM-hosted MCP entry with tool-level policy and managed endpoints."""

    def __init__(self, gateway_url: str) -> None:
        self.gateway_url = gateway_url

    def authorize(self, principal: str, call: ToolCall) -> Decision:
        raise NotImplementedError(
            "Wire APIM policy to authorize the tool call at the boundary"
        )


class ManagedIdentityCredential:
    """A short-lived token for the caller's own managed identity — no standing key."""

    def __init__(self, client_id: str) -> None:
        self.client_id = client_id

    def token(self, principal: str, audience: str) -> str:
        raise NotImplementedError("Wire the Entra token exchange for the caller")


class ApplicationInsightsGatewayAudit:
    """Emit the gateway audit record: caller, tool, decision, session."""

    def emit(self, decision: Decision, on_behalf_of: str, session: str) -> None:
        raise NotImplementedError("Emit the gateway audit record to Application Insights")
