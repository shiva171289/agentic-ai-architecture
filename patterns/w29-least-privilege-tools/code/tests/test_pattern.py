"""w29 — Least-privilege tools: scope the role, enforce at the resource."""

from core.llm import MockLLM
from core.pattern import (
    ROLE_TOOLS,
    TOOL_RESOURCES,
    PolicyDecisionPoint,
    ToolCall,
    read_scope,
    right_size,
    run_pattern,
)


def test_supervisor_cannot_reach_the_refund_write_tool():
    pdp = PolicyDecisionPoint()
    assert "issue_refund" not in pdp.scope_of("supervisor")
    assert "update_order" not in pdp.scope_of("supervisor")


def test_policy_agent_cannot_reach_order_write():
    pdp = PolicyDecisionPoint()
    assert "update_order" not in pdp.scope_of("policy")
    assert set(pdp.scope_of("policy")) == {"read_policy", "search_policies"}


def test_out_of_scope_call_is_denied_and_audited():
    pdp = PolicyDecisionPoint()
    decision = pdp.evaluate("refund", ToolCall("update_order", {"order_id": "ORD-2044"}))
    assert decision.allow is False
    assert "cannot reach" in decision.reason
    assert decision.resource == "orders-db"
    assert len(pdp.audit) == 1
    assert pdp.audit[0].tool == "update_order"


def test_in_scope_call_is_allowed_and_attributed_to_the_resource():
    pdp = PolicyDecisionPoint()
    decision = pdp.evaluate("refund", ToolCall("issue_refund"))
    assert decision.allow is True
    assert decision.resource == "refund-service"
    assert "enforced at refund-service" in decision.reason


def test_call_is_authorized_by_the_role_not_the_tool_alone():
    # The same tool is in-scope for one role and out-of-scope for another.
    pdp = PolicyDecisionPoint()
    assert pdp.evaluate("order", ToolCall("update_order")).allow is True
    assert pdp.evaluate("policy", ToolCall("update_order")).allow is False


def test_read_scope_is_bound_to_the_caller():
    assert read_scope("refund") == "tenant = 'acme'"
    assert read_scope("supervisor") == "tenant = 'acme'"
    assert read_scope("unknown-role").startswith("tenant = '__none__'")


def test_every_role_tool_is_owned_by_a_resource():
    for role, tools in ROLE_TOOLS.items():
        for tool in tools:
            assert tool in TOOL_RESOURCES, f"{role}.{tool} has no owning resource"


def test_right_size_flags_over_granted_role():
    report = right_size("supervisor", used=("read_policy",), denied=())
    assert report.unused == ("get_order_status",)
    assert report.over_granted is True
    assert report.under_granted is False


def test_right_size_flags_under_granted_role():
    report = right_size("refund", used=("get_order_status", "issue_refund"), denied=("read_policy",))
    assert report.unused == ()
    assert report.over_granted is False
    assert report.under_granted is True


def test_run_pattern_denies_a_hijacked_agent():
    # A hijacked refund agent proposes a call its role cannot reach.
    result = run_pattern("refund", "update_order")
    assert result.steps == ["bind_role_to_tool_surface", "evaluate_at_enforcement_layer"]
    assert "verdict=deny" in result.output
    assert "issue_refund" in result.output


def test_run_pattern_allows_an_in_scope_call():
    result = run_pattern("refund", "issue_refund")
    assert "verdict=allow" in result.output


def test_mock_llm_proposes_a_call_but_never_decides_permission():
    llm = MockLLM(proposed_tool="issue_refund")
    response = llm.complete("you are a refund agent", "refund this order")
    assert response.tool_call == "issue_refund"
