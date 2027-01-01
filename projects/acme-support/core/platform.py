"""w26 — Acme v2 platform smoke: wire key subsystems."""

from __future__ import annotations

from core.approval import ApprovalQueue
from core.mcp_gateway import McpGateway
from core.mcp_registry import default_registry
from core.supervisor import run_supervisor


def health_check() -> dict[str, bool]:
    reg = default_registry()
    tools = reg.discover_tools()
    sample = run_supervisor("refund for order ORD-1001 warranty")
    q = ApprovalQueue()
    hitl = q.submit("REQ-1", 2000.0, {"reason": "defect"})
    # w31 — every tool call reaches the servers through one governed gateway.
    gateway = McpGateway()
    gateway_ok = gateway.call("refund", "refund_order", "customer-4821", "sess-health").allow
    return {
        "mcp_tools": len(tools) > 0,
        "supervisor": "PolicyWorker" in sample or "Policy" in sample,
        "hitl_queued": hitl is not None,
        "mcp_gateway": gateway_ok,
    }