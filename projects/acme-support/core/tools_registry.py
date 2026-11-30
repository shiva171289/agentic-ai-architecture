"""w10 — Typed tool registry: schema + allowlist before execution."""

from __future__ import annotations

from dataclasses import dataclass
from typing import Any, Callable

from core.react import ToolCall, ToolResult, check_tool_call, execute_tool
from core.support import load_orders


@dataclass(frozen=True)
class ToolSpec:
    name: str
    description: str
    parameters: dict[str, str]  # param -> type name


ALLOWED_TOOLS: dict[str, ToolSpec] = {
    "get_order_status": ToolSpec(
        name="get_order_status",
        description="Read order status by id",
        parameters={"order_id": "string"},
    ),
}


def validate_call(call: ToolCall) -> str | None:
    if call.name not in ALLOWED_TOOLS:
        return f"tool {call.name!r} not registered"
    return check_tool_call(call)


def invoke(call: ToolCall, *, orders: list[dict] | None = None) -> ToolResult:
    err = validate_call(call)
    if err:
        return ToolResult(call.name, ok=False, error=err)
    orders = orders if orders is not None else load_orders()
    return execute_tool(call, orders)


def list_tools() -> list[ToolSpec]:
    return list(ALLOWED_TOOLS.values())