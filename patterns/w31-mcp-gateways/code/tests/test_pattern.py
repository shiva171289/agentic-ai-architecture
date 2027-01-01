"""w31 — MCP gateways: one governed entry boundary in front of many servers."""

import pytest

from core.llm import MockLLM
from core.pattern import (
    POLICY,
    SERVERS,
    ClientCredentialsExchange,
    DirectPathBlocked,
    McpGateway,
    McpServer,
    ToolCall,
    ToolCallDenied,
    author_policy,
    run_pattern,
)


class FakeClock:
    def __init__(self, start: float = 1000.0) -> None:
        self.now = start

    def __call__(self) -> float:
        return self.now

    def advance(self, seconds: float) -> None:
        self.now += seconds


def test_every_call_passes_the_gateway_and_is_audited():
    gateway = McpGateway()
    gateway.call("acme.agent.refund", ToolCall("refund_order"), "customer-4821", "sess-7f3a")
    gateway.call("acme.agent.logistics", ToolCall("refund_order"), "customer-4821", "sess-7f3a")
    decisions = [r.decision for r in gateway.audit]
    assert decisions == ["allow", "deny"]
    assert gateway.audit[0].line().startswith("caller=acme.agent.refund")
    assert "session=sess-7f3a" in gateway.audit[1].line()


def test_policy_is_per_tool_and_per_caller_not_per_request_count():
    gateway = McpGateway()
    assert gateway.authorize("acme.agent.refund", "refund_order") is True
    assert gateway.authorize("acme.agent.logistics", "refund_order") is False


def test_the_same_tool_is_caller_dependent_at_the_boundary():
    gateway = McpGateway()
    assert gateway.call("acme.agent.policy", ToolCall("search_policy"), "c1", "s1").allow is True
    assert gateway.call("acme.agent.logistics", ToolCall("search_policy"), "c1", "s1").allow is False


def test_the_decision_is_made_outside_the_agent():
    # The agent proposes a tool call; it cannot authorize it. Only the gateway
    # exposes an authorize() call.
    llm = MockLLM(proposed_tool="refund_order")
    response = llm.complete("you are a logistics agent", "refund this order")
    assert response.tool_call == "refund_order"
    # The model carries no authorization decision and no credential.
    assert not hasattr(response, "decision")
    assert not hasattr(response, "credential")


def test_direct_server_call_is_blocked_because_the_gateway_is_the_only_path():
    server = McpServer("acme-refunds", tools=("refund_order",))
    with pytest.raises(DirectPathBlocked):
        server.direct_call("refund_order", "acme.agent.refund")


def test_a_fronted_server_still_refuses_a_direct_reach():
    # Even a server the gateway fronts stays closed to a direct caller: the
    # bypass that turns the gateway into governed traffic beside ungoverned.
    gateway = McpGateway()
    assert "acme-refunds" in gateway.servers
    with pytest.raises(DirectPathBlocked):
        McpServer("acme-refunds", ("refund_order",)).direct_call("refund_order", "acme.agent.refund")


def test_unattended_credential_is_minted_at_the_gateway_by_client_credentials():
    exchange = ClientCredentialsExchange()
    credential = exchange.exchange("acme.agent.refund", "acme.mcp.gateway")
    assert credential.keyless is True
    assert credential.via == "client_credentials"
    assert credential.subject == "acme.agent.refund"
    assert exchange.exchanges == 1


def test_a_credential_bound_to_another_caller_is_refused():
    exchange = ClientCredentialsExchange()
    forged = exchange.exchange("acme.agent.supervisor", "acme.mcp.gateway")
    gateway = McpGateway()
    # refund presents a credential minted for supervisor: refused at the boundary.
    decision = gateway.call(
        "acme.agent.refund", ToolCall("refund_order"), "customer-4821", "sess-7f3a",
        credential=forged,
    )
    assert decision.allow is False
    assert "does not match" in decision.reason


def test_no_static_tool_credential_in_agent_config():
    # The caller passes no credential; the gateway mints one at the boundary.
    gateway = McpGateway()
    decision = gateway.call("acme.agent.policy", ToolCall("search_policy"), "c1", "s1")
    assert decision.allow is True
    assert gateway.exchange.exchanges == 1


def test_an_unknown_tool_is_refused_at_the_boundary():
    gateway = McpGateway()
    decision = gateway.call("acme.agent.refund", ToolCall("drop_database"), "c1", "s1")
    assert decision.allow is False
    assert decision.server is None


def test_in_scope_write_waits_on_the_approval_gate():
    gateway = McpGateway()
    decision = gateway.call("acme.agent.refund", ToolCall("refund_order"), "c1", "s1")
    assert decision.allow is True
    assert decision.needs_approval is True


def test_invoke_raises_on_denial_and_on_unapproved_write():
    gateway = McpGateway()
    with pytest.raises(ToolCallDenied):
        gateway.invoke("acme.agent.logistics", ToolCall("refund_order"), "c1", "s1")
    with pytest.raises(ToolCallDenied):
        gateway.invoke("acme.agent.refund", ToolCall("refund_order"), "c1", "s1", approved=False)
    decision, result = gateway.invoke(
        "acme.agent.refund", ToolCall("refund_order"), "c1", "s1", approved=True
    )
    assert decision.allow is True
    assert result == "acme-refunds:refund_order ok for acme.agent.refund"


def test_discovery_runs_through_the_gateway():
    gateway = McpGateway()
    tools = gateway.discover_tools()
    assert "refund_order" in tools and "search_policy" in tools
    assert tools == sorted(tools)


def test_a_new_server_is_onboarded_once_at_the_gateway():
    gateway = McpGateway()
    assert "acme-shipping" not in gateway.servers
    gateway.register_server("acme-shipping", ("track_shipment",))
    assert "track_shipment" in gateway.discover_tools()
    assert gateway.server_for("track_shipment") == "acme-shipping"


def test_a_new_agent_is_registered_once_at_the_gateway():
    gateway = McpGateway()
    assert gateway.authorize("acme.agent.returns", "update_order") is False
    gateway.register_agent("acme.agent.returns", ("update_order",))
    assert gateway.authorize("acme.agent.returns", "update_order") is True


def test_policy_authored_from_business_rules_drops_unknown_principals():
    compiled = author_policy(
        {
            "acme.agent.refund": ["refund_order", "get_order_status"],
            "acme.agent.typo": ["refund_order"],
        }
    )
    assert compiled == {"acme.agent.refund": ("refund_order", "get_order_status")}
    assert "acme.agent.typo" not in compiled


def test_every_agent_scope_points_only_at_registered_tools():
    known = {tool for tools in SERVERS.values() for tool in tools}
    for principal, tools in POLICY.items():
        for tool in tools:
            assert tool in known, f"{principal}.{tool} is not exposed by a server"


def test_run_pattern_decides_at_the_boundary_and_emits_the_audit_record():
    result = run_pattern(
        principal="acme.agent.refund",
        caller="customer-4821",
        session="sess-7f3a",
        tool="refund_order",
    )
    assert result.steps == [
        "present_principal_at_gateway",
        "decide_at_boundary",
        "emit_audit_record",
    ]
    assert result.decision is not None and result.decision.allow is True
    assert result.audit is not None
    assert result.audit.caller == "acme.agent.refund"
    assert "decision=allow" in result.audit.line()
