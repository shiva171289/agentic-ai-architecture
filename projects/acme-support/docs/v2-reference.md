# Acme v2 — multi-agent reference (w26)

## Logical map

1. **Ingress** — chat + `ticket.created` events (w21)
2. **Supervisor** — routes to policy / logistics / dispute team (w15–w16)
3. **Specialists** — blackboard (w18), A2A messages (w20), case agent + checkpoints (w19)
4. **Data** — KG traversal for symptoms (w25), memory (w13), retrieval gate (w12)
5. **Workflow** — sagas + durable cursor (w22–w23), HITL approvals (w24)
6. **Tools** — MCP registry (w11), typed tool calls (w10)

Run `core.platform.health_check()` after `uv run pytest`.

Tag: **`v2`** with `stage-w26`.