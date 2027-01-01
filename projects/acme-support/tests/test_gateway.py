"""w31 — Central MCP gateway: one governed entry in front of Acme's MCP servers.

The gateway fronts the w11 registry (orders read, policies read, tickets
write-gated), so the exposed tools are exactly ``get_order_status``,
``search_policy``, and ``create_ticket``.
"""

import pytest

from core.mcp_gateway import (
    DirectMcpClient,
    DirectPathBlocked,
    McpGateway,
    caller_policy,
    gateway_report,
)
from core.mcp_registry import McpServer
from core.permissions import ROLE_TOOLS


def test_every_call_through_the_gateway_is_audited():
    gateway = McpGateway()
    gateway.call("policy", "search_policy", "customer-4821", "sess-7f3a")
    gateway.call("logistics", "search_policy", "customer-4821", "sess-7f3a")
    assert [r.decision for r in gateway.audit] == ["allow", "deny"]
    assert gateway.audit[0].line().startswith("caller=acme.agent.policy")
    assert "session=sess-7f3a" in gateway.audit[1].line()


def test_policy_unit_is_caller_and_tool_not_server_or_request_count():
    gateway = McpGateway()
    assert gateway.authorize("policy", "create_ticket") is True
    assert gateway.authorize("logistics", "create_ticket") is False


def test_the_decision_is_made_outside_the_agent():
    # The role scope is compiled onto the caller's principal and evaluated by the
    # gateway; the agent holds no allow/deny logic of its own.
    policy = caller_policy()
    assert policy["acme.agent.policy"] == ROLE_TOOLS["policy"]
    assert policy["acme.agent.logistics"] == ROLE_TOOLS["logistics"]


def test_an_unattended_credential_is_minted_at_the_gateway():
    gateway = McpGateway()
    assert gateway.credentials_minted == 0
    gateway.call("policy", "search_policy", "c1", "s1")
    # The caller passed no credential; the gateway minted one at the boundary.
    assert gateway.credentials_minted == 1


def test_a_tool_not_exposed_by_a_server_is_refused_at_the_boundary():
    # The w11 registry exposes no refunds server, so the gateway denies the call
    # with "not exposed" rather than reaching a server that is not fronted.
    gateway = McpGateway()
    decision = gateway.call("refund", "refund_order", "c1", "s1")
    assert decision.allow is False
    assert decision.server is None


def test_in_scope_write_still_waits_on_the_approval_gate():
    gateway = McpGateway()
    assert gateway.call("policy", "create_ticket", "c1", "s1").needs_approval is True
    assert gateway.call("logistics", "get_order_status", "c1", "s1").needs_approval is False


def test_a_direct_server_reach_is_blocked():
    client = DirectMcpClient("acme-tickets")
    with pytest.raises(DirectPathBlocked):
        client.call("create_ticket", "acme.agent.policy")


def test_discovery_runs_through_the_gateway():
    gateway = McpGateway()
    tools = gateway.discover_tools()
    assert {"get_order_status", "search_policy", "create_ticket"} <= set(tools)


def test_onboarding_a_server_changes_one_place_not_every_agent():
    gateway = McpGateway()
    gateway.registry.register(McpServer("acme-shipping", tools=["track_shipment"]))
    assert gateway.server_for("track_shipment") == "acme-shipping"
    assert "track_shipment" in gateway.discover_tools()


def test_gateway_report_names_the_caller_policy_at_the_boundary():
    report = gateway_report("refund", denied=("update_order",))
    assert report.caller == "acme.agent.refund"
    assert report.tools == ROLE_TOOLS["refund"]
