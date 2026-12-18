"""Week w29 — Least-privilege tools: scope the role, enforce at the resource.

The permission model does NOT live in the prompt. Each specialist role gets the
smallest tool set that does its job, and every call is authorized in the layer
that owns the resource (an IAM policy, a gateway, or a database role).
"""

from __future__ import annotations

from dataclasses import dataclass, field

# The tool surface: tool name -> the resource that owns it. Enforcement happens
# at that resource, not in the model's context.
TOOL_RESOURCES: dict[str, str] = {
    "get_order_status": "orders-db",
    "update_order": "orders-db",
    "read_policy": "policy-store",
    "search_policies": "policy-store",
    "issue_refund": "refund-service",
    "read_customer": "crm",
}

# Each specialist role is scoped to the smallest tool set that does its job.
# The supervisor routes; it does not write. The policy agent reads policy only.
ROLE_TOOLS: dict[str, tuple[str, ...]] = {
    "supervisor": ("get_order_status", "read_policy"),
    "policy": ("read_policy", "search_policies"),
    "order": ("get_order_status", "update_order"),
    "refund": ("get_order_status", "issue_refund"),
}

# Read scope per role. The resource applies this predicate so a broad read grant
# cannot return every tenant's row.
ROLE_READ_SCOPE: dict[str, str] = {
    "supervisor": "tenant = 'acme'",
    "policy": "tenant = 'acme'",
    "order": "tenant = 'acme'",
    "refund": "tenant = 'acme'",
}


@dataclass(frozen=True)
class ToolCall:
    name: str
    args: dict[str, str] = field(default_factory=dict)


@dataclass(frozen=True)
class Decision:
    """The verdict of the enforcement layer — not of the model."""

    allow: bool
    role: str
    tool: str
    reason: str
    resource: str | None = None


class PolicyDecisionPoint:
    """Enforcement layer outside the model.

    A hijacked agent can propose any tool call it likes. This object maps the
    caller's role to the tool surface and decides before the call runs. It
    never reads a permission from the prompt.
    """

    def __init__(
        self,
        roles: dict[str, tuple[str, ...]] | None = None,
        resources: dict[str, str] | None = None,
    ) -> None:
        self.roles = roles if roles is not None else ROLE_TOOLS
        self.resources = resources if resources is not None else TOOL_RESOURCES
        self.audit: list[Decision] = []

    def scope_of(self, role: str) -> tuple[str, ...]:
        """The tool surface bound to this role's identity."""
        return self.roles.get(role, ())

    def evaluate(self, role: str, call: ToolCall) -> Decision:
        granted = self.scope_of(role)
        if call.name not in granted:
            decision = Decision(
                allow=False,
                role=role,
                tool=call.name,
                reason=f"role {role!r} cannot reach {call.name!r}",
                resource=self.resources.get(call.name),
            )
        elif call.name not in self.resources:
            decision = Decision(
                allow=False,
                role=role,
                tool=call.name,
                reason=f"tool {call.name!r} has no owning resource",
                resource=None,
            )
        else:
            resource = self.resources[call.name]
            decision = Decision(
                allow=True,
                role=role,
                tool=call.name,
                reason=f"role {role!r} may call {call.name!r}; enforced at {resource}",
                resource=resource,
            )
        self.audit.append(decision)
        return decision


def read_scope(role: str) -> str:
    """The row predicate the resource applies to this caller's reads."""
    return ROLE_READ_SCOPE.get(role, "tenant = '__none__'")


@dataclass
class RightSizeReport:
    """Right-sizing: measure unused and denied access, then tighten."""

    role: str
    granted: tuple[str, ...]
    used: tuple[str, ...]
    denied: tuple[str, ...]

    @property
    def unused(self) -> tuple[str, ...]:
        return tuple(t for t in self.granted if t not in self.used)

    @property
    def over_granted(self) -> bool:
        return bool(self.unused)

    @property
    def under_granted(self) -> bool:
        return bool(self.denied)


def right_size(
    role: str,
    used: tuple[str, ...],
    denied: tuple[str, ...],
    pdp: PolicyDecisionPoint | None = None,
) -> RightSizeReport:
    pdp = pdp or PolicyDecisionPoint()
    return RightSizeReport(
        role=role,
        granted=pdp.scope_of(role),
        used=used,
        denied=denied,
    )


@dataclass
class RunResult:
    output: str
    steps: list[str] = field(default_factory=list)


def run_pattern(role: str, proposed_tool: str) -> RunResult:
    """Propose a tool call and enforce the role's scope outside the model."""
    steps = ["bind_role_to_tool_surface", "evaluate_at_enforcement_layer"]
    pdp = PolicyDecisionPoint()
    decision = pdp.evaluate(role, ToolCall(proposed_tool))
    verdict = "allow" if decision.allow else "deny"
    output = (
        f"role={role} scope={pdp.scope_of(role)} "
        f"proposed={proposed_tool} verdict={verdict} "
        f"reason={decision.reason}"
    )
    return RunResult(output, steps)
