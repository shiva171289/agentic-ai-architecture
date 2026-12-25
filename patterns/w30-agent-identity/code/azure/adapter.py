"""Azure stub — per-agent managed identity + token exchange.

The identity is outside the model: a distinct managed identity per agent, a
short-lived token from the Entra token service (no standing secret), and an
audit actor per call.
"""

from core.llm import LLM, LLMResponse
from core.pattern import AgentPrincipal, Credential


class FoundryLLM(LLM):
    def complete(self, system: str, user: str) -> LLMResponse:
        raise NotImplementedError("Wire Microsoft Foundry per the w30 template")


class EntraManagedIdentity:
    """A distinct managed identity per agent, with scoped role assignments."""

    def __init__(self, client_id: str) -> None:
        self.client_id = client_id

    def principal(self) -> AgentPrincipal:
        raise NotImplementedError("Wire the per-agent managed identity")


class TokenExchange:
    """Exchange a federated credential for a short-lived access token."""

    def __init__(self, tenant_id: str) -> None:
        self.tenant_id = tenant_id

    def exchange(self, principal: AgentPrincipal, audience: str) -> Credential:
        raise NotImplementedError("Wire the Entra OAuth2/OIDC token exchange")


class ApplicationInsightsAudit:
    """Records which agent acted, on whose behalf, for each session."""

    def emit(self, actor: str, on_behalf_of: str, session: str, tool: str) -> None:
        raise NotImplementedError("Emit the audit actor to Application Insights")
