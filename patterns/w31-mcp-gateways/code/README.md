# w31-mcp-gateways pattern code

Mock-mode sample for **MCP gateways**: front many MCP servers with one governed
gateway that enforces identity, policy, and audit at the boundary, and keep the
agent a caller. Cloud-agnostic core, AWS and Azure adapter stubs, mock LLM.

Run:

```bash
cd code
uv sync --extra dev
uv run pytest
```

No API keys required.

## What it shows

- `McpGateway.call` is the single entry: every call presents the caller's
  principal, is decided at the boundary (`authorize`), and emits an audit record
  — caller, tool, decision, session. There is no second decision point.
- The policy unit is `(agent principal, tool)`, not a server and not a request
  count — so `refund` may call `refund_order` and `logistics` may not.
- `ClientCredentialsExchange` mints a short-lived, unattended credential at the
  gateway; a credential bound to another caller is refused. No static tool key
  sits in agent config.
- `McpServer.direct_call` raises `DirectPathBlocked`: a server the gateway does
  not front is the bypass that makes the boundary decorative.
- `author_policy` compiles authored rules into validated per-tool policy and
  drops unknown principals — a typo cannot silently widen access.
- A write in scope still `needs_approval` (the W24 gate lives on the same path).

## Layout

- `core/llm.py` — mock LLM; proposes a call, never authorizes it
- `core/pattern.py` — the gateway, per-tool policy, client-credentials exchange, audit record
- `aws/` — identity-aware gateway, client-credentials identity, CloudTrail audit stubs
- `azure/` — APIM MCP gateway, managed-identity credential, Application Insights audit stubs
- `tests/` — pytest, no API keys
