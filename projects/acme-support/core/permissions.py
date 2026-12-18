"""w29 — Least-privilege tools: scope each specialist to its role's tools.

The W29 Acme stage. Before this week every specialist reached the whole tool
surface under one broad execution role. Now each role is bound to the smallest
tool set that does its job, and every call is authorized in the layer that owns
the resource — not in a prompt the model (or an attacker) can rewrite.

Reads run under the caller's role so a broad read grant cannot return every
tenant's row. Writes stay behind the w24 approval gate.
"""

from __future__ import annotations

from dataclasses import dataclass, field

# The Acme tool surface: tool name -> the resource that owns it.
TOOL_RESOURCES: dict[str, str] = {
    "get_order_status": "orders-db",
    "update_order": "orders-db",
    "search_policy": "policy-store",
    "create_ticket": "ticketing",
    "refund_order": "refund-service",
}

# Each specialist role gets only the tools its job needs.
ROLE_TOOLS: dict[str, tuple[str, ...]] = {
    "supervisor": ("get_order_status", "search_policy"),
    "policy": ("search_policy", "create_ticket"),
    "logistics": ("get_order_status",),
    "refund": ("get_order_status", "refund_order"),
}

# The row predicate the resource applies to this caller's reads.
ROLE_READ_SCOPE: dict[str, str] = {
    role: "tenant = 'acme'" for role in ROLE_TOOLS
}

# Tools that write. A write in scope still waits on the w24 approval gate.
WRITE_TOOLS: frozenset[str] = frozenset({"update_order", "create_ticket", "refund_order"})


@dataclass(frozen=True)
class ToolCall:
    name: str
    args: dict[str, str] = field(default_factory=dict)


@dataclass(frozen=True)
class Decision:
    allow: bool
    role: str
    tool: str
    reason: str
    resource: str | None = None
    needs_approval: bool = False


class RoleScopedTools:
    """The enforcement layer outside the model: role -> tool surface."""

    def __init__(
        self,
        roles: dict[str, tuple[str, ...]] | None = None,
        resources: dict[str, str] | None = None,
    ) -> None:
        self.roles = roles if roles is not None else ROLE_TOOLS
        self.resources = resources if resources is not None else TOOL_RESOURCES
        self.audit: list[Decision] = []

    def scope_of(self, role: str) -> tuple[str, ...]:
        return self.roles.get(role, ())

    def evaluate(self, role: str, call: ToolCall) -> Decision:
        if call.name not in self.scope_of(role):
            decision = Decision(
                allow=False,
                role=role,
                tool=call.name,
                reason=f"role {role!r} is not scoped to {call.name!r}",
                resource=self.resources.get(call.name),
            )
        else:
            resource = self.resources[call.name]
            decision = Decision(
                allow=True,
                role=role,
                tool=call.name,
                reason=f"role {role!r} may call {call.name!r}; enforced at {resource}",
                resource=resource,
                needs_approval=call.name in WRITE_TOOLS,
            )
        self.audit.append(decision)
        return decision


def read_scope(role: str) -> str:
    return ROLE_READ_SCOPE.get(role, "tenant = '__none__'")


@dataclass
class ScopeReport:
    role: str
    granted: tuple[str, ...]
    used: tuple[str, ...]
    denied: tuple[str, ...]

    @property
    def unused(self) -> tuple[str, ...]:
        return tuple(t for t in self.granted if t not in self.used)


def scope_report(role: str, used: tuple[str, ...], denied: tuple[str, ...]) -> ScopeReport:
    """Right-sizing input: what a role never used and what it was denied."""
    return ScopeReport(
        role=role,
        granted=RoleScopedTools().scope_of(role),
        used=used,
        denied=denied,
    )
