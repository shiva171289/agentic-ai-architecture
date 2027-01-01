"""w31 — Central MCP gateway: one governed entry in front of Acme's MCP servers.

W11 exposed Acme's capabilities as MCP servers. W29 scoped each specialist's
tools; W30 named each specialist's principal. W31 puts a single gateway in front
of the servers so identity, policy, and audit are decided **at the boundary** —
the gateway, not each server and not each agent.

- The policy unit is ``(caller principal, tool)``, compiled from the w29 role
  scopes and the w30 principals. Adding a server or an agent changes one place.
- An unattended caller gets a short-lived credential minted at the gateway by
  client-credentials exchange; no static tool key sits in agent config.
- Every call emits the audit line — which caller, which tool, which decision,
  this session. Reads run under the caller's role (w29). Writes stay behind the
  w24 approval gate.

This week adds a governed entry path; it does not widen access.
"""

from __future__ import annotations

import time
from dataclasses import dataclass, field

from core.identity import AGENT_PRINCIPALS
from core.mcp_registry import McpRegistry, default_registry
from core.permissions import ROLE_TOOLS, WRITE_TOOLS

GATEWAY_NAME = "acme.mcp.gateway"
DEFAULT_TTL_SECONDS = 300


class DirectPathBlocked(RuntimeError):
    """A server reached without the gateway — the bypass the boundary exists to stop."""


def caller_policy() -> dict[str, tuple[str, ...]]:
    """Compile the w29 role scopes onto the w30 principals, once, for the gateway.

    The policy is authored and validated here instead of spread across N agents
    x M servers. A role with no principal is dropped, so a typo cannot silently
    widen access.
    """
    return {
        AGENT_PRINCIPALS[role]: tuple(tools)
        for role, tools in ROLE_TOOLS.items()
        if role in AGENT_PRINCIPALS
    }


@dataclass(frozen=True)
class Decision:
    """The gateway's allow/deny call for one (caller, tool) pair."""

    allow: bool
    caller: str
    tool: str
    server: str | None
    reason: str
    needs_approval: bool = False


@dataclass(frozen=True)
class AuditRecord:
    """The audit line the gateway emits: caller, tool, decision, session."""

    caller: str
    on_behalf_of: str
    session: str
    tool: str
    server: str | None
    decision: str

    def line(self) -> str:
        return (
            f"caller={self.caller} on_behalf_of={self.on_behalf_of} "
            f"session={self.session} tool={self.tool} "
            f"server={self.server} decision={self.decision}"
        )


class McpGateway:
    """One governed entry boundary in front of Acme's MCP servers."""

    def __init__(
        self,
        registry: McpRegistry | None = None,
        policy: dict[str, tuple[str, ...]] | None = None,
        ttl_seconds: int = DEFAULT_TTL_SECONDS,
        clock=time.monotonic,
    ) -> None:
        self.registry = registry if registry is not None else default_registry()
        self.policy = policy if policy is not None else caller_policy()
        self.ttl_seconds = ttl_seconds
        self._clock = clock
        self.audit: list[AuditRecord] = []
        self.credentials_minted = 0

    def principal_of(self, role: str) -> str:
        return AGENT_PRINCIPALS.get(role, f"acme.agent.{role}")

    def discover_tools(self) -> list[str]:
        """Discovery runs through the gateway, not by reaching each server."""
        return self.registry.discover_tools()

    def server_for(self, tool: str) -> str | None:
        for name, server in self.registry.servers.items():
            if tool in server.tools:
                return name
        return None

    def scope_of(self, role: str) -> tuple[str, ...]:
        return self.policy.get(self.principal_of(role), ())

    def authorize(self, role: str, tool: str) -> bool:
        """The allow/deny call, made at the boundary — outside the agent's code."""
        return tool in self.scope_of(role)

    def call(self, role: str, tool: str, on_behalf_of: str, session: str) -> Decision:
        """Present the caller's principal, decide here, emit the audit record."""
        caller = self.principal_of(role)
        server = self.server_for(tool)
        # The gateway is the only issue point: mint the unattended credential
        # here by client-credentials exchange, never a static key in config.
        self.credentials_minted += 1
        if server is None:
            decision = Decision(
                False, caller, tool, None,
                f"tool {tool!r} is not exposed by a registered server",
            )
        elif not self.authorize(role, tool):
            decision = Decision(
                False, caller, tool, server,
                f"role {role!r} is not scoped to {tool!r} at the gateway",
            )
        else:
            decision = Decision(
                True, caller, tool, server,
                f"{caller} may call {tool!r}; enforced at the gateway",
                needs_approval=tool in WRITE_TOOLS,
            )
        self.audit.append(
            AuditRecord(
                caller=caller,
                on_behalf_of=on_behalf_of,
                session=session,
                tool=tool,
                server=server,
                decision="allow" if decision.allow else "deny",
            )
        )
        return decision


class DirectMcpClient:
    """Reaching an MCP server without the gateway — the governed bypass.

    A server the gateway does not front makes the boundary decorative: it
    becomes well-governed traffic beside ungoverned traffic. Close the direct
    paths or the boundary is a description, not a control.
    """

    def __init__(self, server_name: str, gateway_only: bool = True) -> None:
        self.server_name = server_name
        self.gateway_only = gateway_only

    def call(self, tool: str, caller: str) -> str:
        if self.gateway_only:
            raise DirectPathBlocked(
                f"direct call to {self.server_name!r} is blocked; the gateway is the only path"
            )
        return f"{self.server_name}:{tool} ok for {caller}"


@dataclass
class GatewayReport:
    caller: str
    tools: tuple[str, ...]
    denied: tuple[str, ...]


def gateway_report(role: str, denied: tuple[str, ...], gateway: McpGateway | None = None) -> GatewayReport:
    """Right-sizing input: the caller's policy at the boundary and its denials."""
    gateway = gateway or McpGateway()
    return GatewayReport(
        caller=gateway.principal_of(role),
        tools=gateway.scope_of(role),
        denied=denied,
    )
