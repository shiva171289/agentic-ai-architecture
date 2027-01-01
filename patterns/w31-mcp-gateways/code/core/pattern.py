"""Week w31 — MCP gateways: one governed entry boundary in front of many servers.

W11 turned capabilities into discoverable MCP servers; W29 scoped *what* each
agent may do and W30 named *who* the agent is. W31 asks where the governed
boundary lives. The answer this sample encodes: **front every MCP server with
one gateway that enforces identity, policy, and audit at the boundary, and keep
the agent a caller.**

Three rules make the pattern:

1. One governed entry boundary in front of the servers. Agents and people reach
   every tool through the gateway; the gateway, not each server and not each
   agent, is where access is decided.
2. Identity, policy, and audit attach at that boundary. The caller's principal
   is presented at the gateway; the gateway applies the per-tool scope and makes
   the allow/deny call *outside the agent's code*; the gateway emits the audit
   record.
3. The gateway is the only path. A direct server-to-agent connection is the
   bypass that turns the gateway into well-governed traffic beside an ungoverned
   one.

Nothing here talks to a real cloud. The AWS and Azure adapters show where each
piece lands; the core is cloud-agnostic.
"""

from __future__ import annotations

import time
from dataclasses import dataclass, field

# The gateway's own identity — the audience an unattended agent asks for.
GATEWAY_NAME = "acme.mcp.gateway"

# The MCP servers fronted by the gateway: server name -> the tools it exposes.
# A server becomes reachable by being attached here, once — not by being
# re-pointed in every agent's config.
SERVERS: dict[str, tuple[str, ...]] = {
    "acme-orders": ("get_order_status", "update_order"),
    "acme-policies": ("search_policy",),
    "acme-tickets": ("create_ticket",),
    "acme-refunds": ("refund_order",),
}

# Per-tool, per-caller policy. The unit is (agent principal, tool) — not a
# server and not a request count. This is W29's scope re-expressed at the
# boundary, authored in one place instead of N x M agent/server pairs.
POLICY: dict[str, tuple[str, ...]] = {
    "acme.agent.supervisor": ("get_order_status", "search_policy"),
    "acme.agent.policy": ("search_policy", "create_ticket"),
    "acme.agent.logistics": ("get_order_status",),
    "acme.agent.refund": ("get_order_status", "refund_order"),
}

# Tools that write. An in-scope write still waits on the W24 approval gate, and
# the gateway is where that hook lives.
WRITE_TOOLS: frozenset[str] = frozenset({"update_order", "create_ticket", "refund_order"})

# A one-time authorization hop, not a session: credentials are short-lived.
DEFAULT_TTL_SECONDS = 300


class DirectPathBlocked(RuntimeError):
    """A server reached without the gateway — the bypass the boundary exists to stop."""


class ToolCallDenied(PermissionError):
    """The gateway made the allow/deny call and denied it, outside the agent."""


@dataclass(frozen=True)
class ToolCall:
    tool: str
    args: dict[str, str] = field(default_factory=dict)


@dataclass(frozen=True)
class GatewayCredential:
    """A short-lived, unattended credential minted at the gateway.

    Obtained by client-credentials exchange, never a static tool key in agent
    config. ``subject`` is the caller's own principal (W30), so the credential
    cannot be replayed for a different caller.
    """

    subject: str
    audience: str
    issued_at: float
    ttl_seconds: int
    via: str = "client_credentials"
    keyless: bool = True

    def is_expired(self, now: float) -> bool:
        return now >= self.issued_at + self.ttl_seconds


class ClientCredentialsExchange:
    """Mints unattended credentials at the boundary.

    The gateway is the only issue point, so no agent carries a standing tool
    secret. This is the unattended-agent path named for agent gateways.
    """

    def __init__(self, ttl_seconds: int = DEFAULT_TTL_SECONDS, clock=time.monotonic) -> None:
        self.ttl_seconds = ttl_seconds
        self._clock = clock
        self.exchanges = 0

    def exchange(self, principal: str, audience: str) -> GatewayCredential:
        self.exchanges += 1
        return GatewayCredential(
            subject=principal,
            audience=audience,
            issued_at=self._clock(),
            ttl_seconds=self.ttl_seconds,
        )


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


@dataclass
class McpServer:
    """An MCP server fronted by the gateway.

    ``gateway_only`` is not a preference: a server the gateway does not front is
    the shadow endpoint that makes the boundary decorative. A direct call is
    refused at the server.
    """

    name: str
    tools: tuple[str, ...]
    gateway_only: bool = True

    def direct_call(self, tool: str, caller: str) -> str:
        if self.gateway_only:
            raise DirectPathBlocked(
                f"direct call to {self.name!r} is blocked; the gateway is the only path"
            )
        return f"{self.name}:{tool} ok for {caller}"


def author_policy(rules: dict[str, list[str]]) -> dict[str, tuple[str, ...]]:
    """Translate authored rules into validated per-tool policy.

    Authoring happens from the rules the business already writes, not a new
    language; the gateway consumes the compiled result. Rules naming an unknown
    principal are dropped, so a typo cannot silently widen access.
    """
    known = set(POLICY)
    return {p: tuple(tools) for p, tools in rules.items() if p in known}


class McpGateway:
    """One governed entry boundary in front of the MCP servers.

    Every call passes the gateway. The gateway presents the caller's principal,
    applies the per-tool policy (outside the agent's code), and emits the audit
    record. The agent stays a caller on the other side.
    """

    def __init__(
        self,
        servers: dict[str, tuple[str, ...]] | None = None,
        policy: dict[str, tuple[str, ...]] | None = None,
        exchange: ClientCredentialsExchange | None = None,
    ) -> None:
        self.servers = dict(servers if servers is not None else SERVERS)
        self.policy = dict(policy if policy is not None else POLICY)
        self.exchange = exchange or ClientCredentialsExchange()
        self.audit: list[AuditRecord] = []

    def register_server(self, name: str, tools: tuple[str, ...]) -> None:
        """Onboard a server once, at the gateway — not in every agent's config."""
        self.servers[name] = tuple(tools)

    def register_agent(self, principal: str, tools: tuple[str, ...]) -> None:
        """Register a new caller once, at the gateway — not in every server."""
        self.policy[principal] = tuple(tools)

    def discover_tools(self) -> list[str]:
        """Discovery through the gateway, not by reaching each server."""
        out: set[str] = set()
        for tools in self.servers.values():
            out.update(tools)
        return sorted(out)

    def server_for(self, tool: str) -> str | None:
        for name, tools in self.servers.items():
            if tool in tools:
                return name
        return None

    def scope_of(self, principal: str) -> tuple[str, ...]:
        return self.policy.get(principal, ())

    def authorize(self, principal: str, tool: str) -> bool:
        """The allow/deny call, made at the boundary — not in the agent."""
        return tool in self.scope_of(principal)

    def call(
        self,
        principal: str,
        call: ToolCall,
        on_behalf_of: str,
        session: str,
        credential: GatewayCredential | None = None,
    ) -> Decision:
        """Present the principal, decide at the boundary, emit the audit line.

        An unattended caller gets a credential minted here by client-credentials
        exchange. A caller that presents a credential for a different principal
        is refused: the credential is bound to the caller.
        """
        server = self.server_for(call.tool)
        if credential is None:
            credential = self.exchange.exchange(principal, GATEWAY_NAME)
        if credential.is_expired(time.monotonic()):
            decision = Decision(False, principal, call.tool, server, "credential expired")
        elif credential.subject != principal:
            decision = Decision(
                False, principal, call.tool, server,
                "credential subject does not match the caller",
            )
        elif server is None:
            decision = Decision(
                False, principal, call.tool, None,
                f"tool {call.tool!r} is not exposed by a registered server",
            )
        elif not self.authorize(principal, call.tool):
            decision = Decision(
                False, principal, call.tool, server,
                f"{principal} is not scoped to {call.tool!r}",
            )
        else:
            decision = Decision(
                True, principal, call.tool, server,
                f"{principal} may call {call.tool!r}; enforced at the gateway",
                needs_approval=call.tool in WRITE_TOOLS,
            )
        self.audit.append(
            AuditRecord(
                caller=principal,
                on_behalf_of=on_behalf_of,
                session=session,
                tool=call.tool,
                server=server,
                decision="allow" if decision.allow else "deny",
            )
        )
        return decision

    def invoke(
        self,
        principal: str,
        call: ToolCall,
        on_behalf_of: str,
        session: str,
        approved: bool = False,
    ) -> tuple[Decision, str | None]:
        """The only path to a tool. Denials raise; gated writes need approval."""
        decision = self.call(principal, call, on_behalf_of, session)
        if not decision.allow:
            raise ToolCallDenied(decision.reason)
        if decision.needs_approval and not approved:
            raise ToolCallDenied(f"{call.tool!r} is a write and waits on the approval gate")
        return decision, f"{decision.server}:{call.tool} ok for {principal}"


@dataclass
class RunResult:
    output: str
    steps: list[str] = field(default_factory=list)
    decision: Decision | None = None
    audit: AuditRecord | None = None


def run_pattern(
    principal: str,
    caller: str,
    session: str,
    tool: str,
    gateway: McpGateway | None = None,
) -> RunResult:
    """Front one call with the gateway: decide at the boundary, log the outcome."""
    steps = ["present_principal_at_gateway", "decide_at_boundary", "emit_audit_record"]
    gateway = gateway or McpGateway()
    decision = gateway.call(principal, ToolCall(tool), on_behalf_of=caller, session=session)
    audit = gateway.audit[-1]
    output = (
        f"caller={principal} tool={tool} decision={'allow' if decision.allow else 'deny'} "
        f"server={decision.server} on_behalf_of={caller} session={session}"
    )
    return RunResult(output, steps, decision, audit)
