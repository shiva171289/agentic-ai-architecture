"""w11 — Mock MCP-style registry for Acme tool servers."""

from __future__ import annotations

from dataclasses import dataclass, field

from core.tools_registry import ALLOWED_TOOLS, list_tools


@dataclass
class McpServer:
    name: str
    tools: list[str]
    writes_allowed: bool = False


@dataclass
class McpRegistry:
    servers: dict[str, McpServer] = field(default_factory=dict)

    def register(self, server: McpServer) -> None:
        self.servers[server.name] = server

    def discover_tools(self) -> list[str]:
        out: list[str] = []
        for srv in self.servers.values():
            out.extend(srv.tools)
        return sorted(set(out))


def default_registry() -> McpRegistry:
    reg = McpRegistry()
    reg.register(McpServer("acme-orders", tools=["get_order_status"]))
    reg.register(McpServer("acme-policies", tools=["search_policy"], writes_allowed=False))
    reg.register(McpServer("acme-tickets", tools=["create_ticket"], writes_allowed=False))
    assert list_tools()
    return reg