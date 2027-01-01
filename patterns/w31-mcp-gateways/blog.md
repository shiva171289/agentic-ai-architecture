---
title: "MCP gateways: one governed entry in front of many MCP servers"
description: "MCP gateways: front many MCP servers with one identity-aware, policy-checked, auditable entry boundary, and keep the agent a caller."
pubDate: 2027-01-01
patternWeek: w31
level: Production
acmeStage: w31
readMinutes: 11
spineLayers: "3,4"
---

# MCP gateways: one governed entry in front of many MCP servers

Last week we gave each agent its own principal. This week asks where that principal is **checked**. Once you have several MCP servers and several agents, the permission model lives in N×M places — every agent's config and every server's own check. Add one server and every agent must be re-pointed; add one agent and every server must learn a new principal. There is no single point where "which agent, calling which tool, on whose behalf, this session" is decided and logged.

## TLDR

- Use one identity-aware **gateway** to front many MCP servers.
- The agent stays a **caller**, not the policy decision point.
- Policy is evaluated **per tool and per caller**, outside the agent's code.
- An **OAuth 2.0 client-credentials exchange** mints the credential for unattended agents at the boundary.
- Every call leaves an **attributable audit record**.

## What you will learn

- How to place one governed entry boundary in front of a fleet of MCP servers.
- How to bind the caller's identity to each tool call, for people and for agents.
- How to enforce per-tool, per-caller policy outside the agent — and why that placement matters.
- How to emit an audit record that names the caller, the tool, the decision, and the session.
- How to keep the boundary protocol-shaped so the client on the other side stays interchangeable.

## Concepts

| Term | Plain explanation | Why it matters |
|------|-------------------|----------------|
| **MCP gateway** | A single entry point that fronts many Model Context Protocol (MCP) servers and checks, routes, and logs every call. | Replaces an N×M access matrix with one decision point. |
| **Entry boundary** | The first point where a call from an agent or a person enters the governed system. | If a call can bypass it, the boundary is decorative. |
| **Principal** | The authenticated identity of the caller, whether human or agent. | It is the unit of authorization and the field in the audit record. |
| **Tool-level policy** | An access rule scoped to a specific tool and caller, enforced at the gateway. | Governs *which tool, called by which caller* — not just request volume. |
| **Client-credentials exchange** | An OAuth 2.0 (an open authorization standard) flow where an unattended agent trades a registration for a short-lived token. | Removes the static tool key from agent config. |
| **Audit record** | A log line capturing who called which tool, the decision, and the session. | Required for compliance and for incident tracing. |
| **Shadow server** | An MCP server reached directly, outside the gateway's governance. | The bypass that turns a boundary into well-governed traffic beside an ungoverned one. |
| **Control plane** | The centralized system that manages the gateway, its policies, and access. | One place to author policy and onboard servers and agents. |

## Prerequisites

- **w11 — MCP servers:** turns capabilities into discoverable endpoints. W31 fronts them with one gateway.
- **w10 — Tool calling:** the typed call the gateway authorizes.
- **w15 — Supervisor pattern:** the routing layer whose specialists now reach tools through the gateway.
- **w24 — Human-in-the-loop:** the write approval gate, which hangs off the same boundary.
- **w29 — Least-privilege tools:** scopes *what* each agent may do; W31 re-expresses that scope as per-tool gateway policy.
- **w30 — Agent identity:** names *who* the agent is; W31 checks that principal at the entry.

## Context

Acme Manufacturing runs specialist agents — a supervisor, and policy, logistics, and refund agents — over an MCP registry that exposes orders read, policies read, and tickets write-gated. Today each agent connects to each server directly, so the permission model is spread across the fleet. Four constraints shape the decision:

- **Latency:** a gateway hop must not break the p95 (95th-percentile) budget for tier-1 replies.
- **Cost:** every gateway decision (auth, policy, route) must be attributable in traces.
- **Compliance:** every tool call must record which agent acted, on whose behalf, and the allow or deny outcome.
- **Governance:** writes stay behind the w24 approval gate; this week adds a governed entry path, not wider access.

## Pattern

Think of a single staffed front desk for a building full of locked server rooms. Everyone — contractors and staff — checks in at the desk. The desk verifies identity, checks the access rule for the room requested, and logs the visit before routing the visitor. The identity is verified at the door, not by each room, and no room can be reached around the desk.

The MCP gateway has three parts:

1. **One entry boundary in front of the servers.** Agents and people reach every tool through the gateway. The gateway, not each server and not each agent, is where access is decided.
2. **Identity, policy, and audit attached at the boundary.** The caller's principal (w30) is presented at the gateway; the gateway applies the scope (w29) and makes the allow or deny call outside the agent's code; the gateway emits the audit record.
3. **The gateway as the only path.** A direct server-to-agent connection is the bypass. Close the direct paths by network and credential scope, or the boundary governs only the traffic that happens to go through it.

## Architecture

The diagram in `diagram.mmd` walks the flow. A person and a specialist agent both reach the **gateway** — one entry, shared. The gateway resolves the caller's **principal**, the identity from w30.

For each requested tool, **per-tool policy** decides allow or deny *outside the agent's code*: the rule is keyed on the caller and the tool, not on the server and not on a request count. When the call is allowed, the gateway mints a **short-lived credential** for an unattended agent by a client-credentials exchange, then routes to the fronted MCP server — `acme-orders` for `get_order_status`, `acme-policies` for `search_policy`, `acme-tickets` for the gated `create_ticket`. An **audit record** names the caller, the tool, the decision, and the session.

The telling property is the same as last week's, one layer up. If a refund is denied, the log names the calling agent and the tool — not "the AI system". And a **direct server-to-agent path is blocked**: the box the diagram draws as a bypass is exactly the exposure that makes a boundary decorative if it is left open.

## Scenario ladder

The full family of variants. Only this week's row is implemented now.

| Variant | When you need it | This week | Ships |
|---------|------------------|-----------|-------|
| Direct agent-to-server connections (no gateway) | Never for governance — the permission model lives in N×M pairs | No | anti-pattern |
| Classic API gateway only (quotas, caching, managed endpoints) | You only need request-volume control, not per-tool, per-caller policy | No | anti-pattern |
| Per-agent policy enforced in the caller | Never — the decision sits inside the component under attack | No | anti-pattern |
| **One MCP gateway fronting many servers, agent stays a caller** | Agents and people must attribute each call and apply per-tool policy at one boundary | **Yes** | w31 |
| Unattended-agent credential via client-credentials exchange | The caller is an unattended agent; a static tool key in config is unacceptable | Partial (unattended path in the sample) | w31 |
| Vendor-native gateway inside one runtime's control plane | You accept single-runtime integration and a portability trade-off | Partial (single-cloud path) | w31 |
| Offline evaluations of the gateway policy | A golden set for the allow/deny and audit claims | No | w32 |
| OTel tracing of gateway decisions | Trace supervisor → gateway → tools, with the gateway decision as the span root | No | w34 |
| Reliability and fallbacks | Degraded mode when the gateway is unavailable | No | w36 |

## When not to use

- **One server, one agent.** If the server already enforces that caller's identity at the resource, a gateway adds a hop and an asset to operate for no new decision.
- **You only need quotas and caching.** An incumbent API gateway may already cover request volume and managed endpoints. A new agent-specific gateway earns its place only when *agent identity + per-tool policy + tool-call audit* are the requirements.
- **You cannot make the gateway the only path.** If a hundred servers stay directly reachable, you have built a governed bypass, not a boundary.
- **There is no enforcing layer behind the gateway.** A policy the gateway names but no resource honours is a description, not a control.
- **You cannot attribute or observe the decisions.** Without per-call records, you cannot tell a working boundary from one that denies legitimate calls.
- **The latency budget cannot absorb a per-call authorization hop.** If the resource already enforces the caller's role and the budget is tight, do not add the hop.

## Try it

The Acme increment this week adds a central gateway in front of the w11 MCP registry.

1. Change to the Acme support directory: `cd projects/acme-support`.
2. Open `core/mcp_gateway.py`. Read `McpGateway.call`: every tool call passes the gateway, which decides at the boundary and emits the audit record.
3. Run the gateway suite: `uv run pytest tests/test_gateway.py`.
4. Note the tests that prove the boundary: every call is audited; policy is per caller and tool; a direct server reach is blocked; an in-scope write still needs approval.
5. Run the whole suite: `uv run pytest`.

Everything runs in mock mode — no API keys. The stage is tagged `stage-w31` and logged in `projects/acme-support/STAGES.md`.

## Architect's notebook

| Field | Notes |
|-------|-------|
| Decision | One identity-aware entry boundary in front of the MCP servers; the gateway decides identity, per-tool policy, and audit, and the agent stays a caller |
| Rejected alternative | Direct agent-to-server connections, or per-agent policy enforced in the caller |
| Top failure mode | A direct server path left open — the gateway governs its traffic and nothing else |
| Cost hint | Mock mode is near-zero; managed cloud is dominated by model tokens plus a per-call gateway step (order of magnitude, unverified) |
| NFRs | Latency (a per-call authorization hop), security (blast radius and bypass closure), audit (per-call attribution), availability (the gateway as a new single point of failure) |

## Reference implementation

- Pattern sample: `patterns/w31-mcp-gateways/code/README.md` — the gateway, per-tool policy, client-credentials exchange, and audit record, with a blocked direct path.
- Acme spine: `projects/acme-support/core/mcp_gateway.py` — the gateway fronting the w11 MCP registry.

## AWS

- **One identity-aware MCP gateway** in front of the servers — the flagship case fronts Jira, GitHub, and Splunk for "nearly 6,500 people and a growing number of AI agents" (#37).
- **The caller's principal presented at the boundary**, with every action attributable to a named identity (#37).
- **Tool-level policy decided outside the agent's code** (#54), authored from the natural-language rules the business already writes (#85).
- **An OAuth 2.0 client-credentials exchange** minting a short-lived, revocable machine identity for unattended agents, through governed gateway inference targets (#30).
- **An audit record on every call** — caller, tool, decision, session (#37).

Verify current service names and the gateway and policy APIs in AWS documentation.

## Azure

- **APIM (Azure API Management)** with managed MCP endpoints as the candidate entry.
- **Entra managed identity** per caller, presented at the boundary.
- **APIM policy** per tool, deciding at the boundary.
- **Entra client-credentials** exchange for unattended callers.
- **Application Insights plus Entra sign-in logs** for the audit record.

The corpus this window has **no named Azure MCP gateway**, so the Azure column is an assembly of generic services and must be verified in Microsoft Learn. Treat it as an **Open question**, not a corpus-backed claim.

## Production checklist

- [ ] The gateway is the only path to the servers.
- [ ] The allow/deny decision happens outside the agent's code.
- [ ] Policy is authored per tool and per caller, in one place.
- [ ] The credential is short-lived and minted at the boundary — no static tool key in agent config.
- [ ] Every call emits an audit record: caller, tool, decision, session.
- [ ] The gateway is monitored as a dependency, with failure rehearsed.
- [ ] Preview products are not treated as committed control planes.
- [ ] Server onboarding is treated as a permission grant, not a wiring task.

## Next week

**w32 — Offline evaluations:** a golden set that scores the gateway's allow/deny and audit claims.

## Further reading

- AWS: how a shared, identity-aware MCP gateway fronts enterprise systems for people and agents (#37).
- AWS: unattended model access via a client-credentials grant and revocable machine identities (#30).
- AWS: policy makes the allow/deny decision outside the agent's code (#54).
- AWS: natural-language rules authored into validated policies (#85).
- Google Cloud: unified agent identities, Agent Registry, Model Armor, and Layer 7 tool-level policies on GKE (#132).
- Google Cloud: Apigee X adds token-aware quotas, semantic caching, and managed MCP endpoints on one platform (#194).
- Google Cloud: MCP servers connected straight into mission-critical environments; continuous vetting and governance (#181).
- LangChain: Tool Gateway handles credentials, identity, and access for every tool call, with policies, approvals, and traces (#151).
- Google Developers: a managed A2A 0.3.0 proxy with least-privilege IAM (#224).

## Disclaimer

Views and examples are my own, for learning purposes, and do not represent my employer.
