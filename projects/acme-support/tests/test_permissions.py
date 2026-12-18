"""w29 — Least-privilege tools: role-scoped tools for Acme specialists."""

from core.permissions import (
    ROLE_TOOLS,
    TOOL_RESOURCES,
    RoleScopedTools,
    ToolCall,
    read_scope,
    scope_report,
)


def test_supervisor_cannot_refund():
    scoped = RoleScopedTools()
    assert "refund_order" not in scoped.scope_of("supervisor")
    decision = scoped.evaluate("supervisor", ToolCall("refund_order", {"order_id": "ORD-1001"}))
    assert decision.allow is False
    assert decision.resource == "refund-service"


def test_policy_agent_cannot_write_orders():
    scoped = RoleScopedTools()
    assert scoped.evaluate("policy", ToolCall("update_order")).allow is False


def test_same_tool_is_role_dependent():
    scoped = RoleScopedTools()
    assert scoped.evaluate("refund", ToolCall("refund_order")).allow is True
    assert scoped.evaluate("logistics", ToolCall("refund_order")).allow is False


def test_in_scope_write_waits_on_the_approval_gate():
    scoped = RoleScopedTools()
    decision = scoped.evaluate("refund", ToolCall("refund_order"))
    assert decision.allow is True
    assert decision.needs_approval is True


def test_in_scope_read_needs_no_approval():
    scoped = RoleScopedTools()
    decision = scoped.evaluate("logistics", ToolCall("get_order_status"))
    assert decision.allow is True
    assert decision.needs_approval is False


def test_denials_are_audited():
    scoped = RoleScopedTools()
    scoped.evaluate("policy", ToolCall("refund_order"))
    assert scoped.audit and scoped.audit[-1].allow is False
    assert scoped.audit[-1].role == "policy"


def test_read_scope_is_bound_to_the_caller():
    assert read_scope("refund") == "tenant = 'acme'"
    assert read_scope("ghost").startswith("tenant = '__none__'")


def test_every_role_tool_has_an_owning_resource():
    for role, tools in ROLE_TOOLS.items():
        for tool in tools:
            assert tool in TOOL_RESOURCES, f"{role}.{tool} is unscoped"


def test_scope_report_flags_unused_tools():
    report = scope_report("supervisor", used=("search_policy",), denied=())
    assert report.unused == ("get_order_status",)
