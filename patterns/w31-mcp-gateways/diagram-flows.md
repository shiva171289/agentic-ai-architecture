# Diagram flows — w31

Named flows for the Acme MCP gateway. Walk each box in `diagram.mmd` in the blog **Architecture** section.

| Flow | Behavior |
|------|----------|
| Happy path | A person or an agent reaches a tool through the gateway. The gateway resolves the caller's principal (W30), applies the per-tool policy (W29) outside the agent's code, routes to the server, and emits the audit record — caller, tool, decision, session. |
| Per-tool, per-caller decision | Two agents call the same tool. The gateway allows `acme.agent.policy` to `create_ticket` and denies `acme.agent.logistics`, because the policy unit is the `(caller, tool)` pair — not a server and not a request count. |
| Unattended credential | The agent presents its principal; the gateway mints a short-lived credential by OAuth 2.0 client-credentials exchange. No static tool key sits in agent config. |
| Write approval | An in-scope write (`create_ticket`) is allowed by policy but still `needs_approval`: the W24 gate hangs off the same boundary, so the governed entry and the approval are one path. |
| Target not exposed | The W11 registry fronts no refunds server, so a `refund_order` call is denied at the gateway with "not exposed" — the gateway is the asset boundary, and an unregistered server is not reachable through it. |
| Direct path (bypass) | A server reached without the gateway. The call is blocked at the server and logged as the bypass; a reachable direct endpoint turns the gateway into well-governed traffic beside an ungoverned one. |
| Onboarding | A new server or a new agent is registered once — at the gateway — not re-pointed in every agent's config or taught to every server. |
| Policy drift | The gateway's compiled policy and a resource's own check diverge; the stricter one silently wins. Mitigate by owning the policy in one place and testing it against the real path. |
| Gateway outage | One gateway serves every call, so its outage stops every tool path. Mitigate by rehearsing failure and defining a degraded mode (W36), and by not inventing an SLO the corpus does not give. |
| Acme stage | The w11 MCP registry (orders read, policies read, tickets write-gated) is fronted by one governed gateway; every specialist reaches every tool through that single identity-aware, policy-checked entry. |
