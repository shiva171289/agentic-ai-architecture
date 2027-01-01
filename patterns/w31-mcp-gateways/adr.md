# ADR — MCP gateways

**Status:** proposed
**Week:** w31
**Level:** Production · **Pillars:** 5 (tool architecture), 6 (identity), 7 (security), 8 (governance), 10 (observability)

## Context

Acme Support is in production hardening (Acme v3, w28–w39). W11 turned capabilities into discoverable MCP servers (orders read, policies read, tickets write-gated). W29 scoped *what* each specialist agent may do; W30 gave each agent its own non-human principal and put that principal in the audit log. W31 asks the composition question: **once several MCP servers and several agents exist, where does the governed boundary live?**

Acme Support runs specialist agents (supervisor, policy, order, refund) over a shared tool surface (w15–w26). W29 gave each agent a scoped role and W30 gave each a name. But the scopes and the names are only enforced where the call is *decided*. Today each agent connects to each MCP server directly, so the permission model lives in N×M places — every agent's config and every server's own check. Add one server and every agent must be re-pointed; add one agent and every server must learn a new principal. There is no single point where "which agent, calling which tool, on whose behalf, this session" is decided and logged.

The problem is not a missing scope or a missing principal. It is that the enforcement point is *distributed*. Identity (`#30`, `#37`), policy (`#54`, `#85`), discovery (`#229`), and audit all need one place to attach.

Constraints for Acme Support:

- Latency: a gateway hop must not break the p95 budget for tier-1 replies.
- Cost: every gateway decision (auth, policy, route) must be attributable in traces.
- Compliance: every tool call records which agent acted, on whose behalf, and the allow/deny outcome.
- Governance: writes stay behind approval gates (w24); this week adds a governed entry path, not wider access.

The 2026-12-18 → 2027-01-01 corpus converges on one architecture: **front many MCP servers with one gateway that enforces identity, policy, and audit at the boundary, and keep the agent a caller.** The flagship case is an AWS customer story: a **"shared, identity-aware Model Context Protocol (MCP) gateway"** on Amazon Bedrock AgentCore that gives **"nearly 6,500 people and a growing number of AI agents governed, Okta-authenticated access to enterprise systems … with every action attributable to a named identity"** (#37). The same gateway construct carries model access for unattended agents — **"short-lived, revocable machine identity and governed access to models through … gateway inference targets, using the OAuth 2.0 client credentials grant"** (#30). The vendor field is converging on the word *gateway*: **LangSmith Tool Gateway** **"handles credentials, identity, and access for every agent tool call, with policies, approvals, and traces"** (#151); Google's **Agent Gateway** brings **"unified agent identities, Agent Registry integration, Model Armor prompt-injection screening, and Layer 7 tool-level policies to GKE-hosted agents and MCP servers"** (#132); **Apigee X** offers **"native token-aware quotas, semantic caching, Model Armor safety checks, and managed Model Context Protocol (MCP) endpoints on one enterprise platform"** (#194). This is a *control-plane placement* decision, and the agent stays a caller.

## Decision

We adopt **MCP gateways** for this stage, with three parts:

1. **Put one governed entry boundary in front of the MCP servers.** Agents and people reach every tool through the gateway. The gateway, not each server and not each agent, is where access is decided (#37).
2. **Attach identity, policy, and audit at the boundary.** The caller's principal (W30) is presented at the gateway; the gateway applies the scope (W29) and makes the allow/deny call **"outside the agent's code"** (#54); the gateway emits the audit record (#37).
3. **Make the gateway the only path.** Direct server-to-agent connections are the bypass that turns the gateway into well-governed traffic beside ungoverned traffic (#181). Close the direct paths (network + credential scope) or the boundary is decorative.

Operational detail:

- Front Acme's W11 registry (orders read, policies read, tickets write-gated) with one gateway. Agents and people present the same kind of principal; the gateway resolves it to a per-tool decision (#37).
- Present the W30 principal at the gateway, and mint unattended credentials there by client-credentials exchange rather than a key in agent config (#30). No static tool credential in agent config.
- Express the W29 scope as gateway policy per tool, not per server: "which agent, called which tool, on whose behalf" (#132). Keep the decision out of the agent (#54).
- Author the policy from the rules Acme already writes, not from a new language: natural-language rules are translated to validated policies (#85).
- Wire the w24 write approval to the same boundary: **"human approval hooks on every write"** (#194), and an agent that **"plan[s] changes for an operator to approve"** (#202). The tickets write path stays gated.
- Emit the audit record at the gateway: the caller, the tool, the decision, this session (#37). This is the attribute W34 (OpenTelemetry tracing) will carry as the span root.
- Keep the boundary protocol-shaped, not product-shaped. MCP clients already reach tools **"natively via Model Context Protocol"** across **"Claude Code, Google Antigravity, and OpenAI Codex"** (#177); the platform side now offers a **"fully managed, remote MCP server"** and **"a gRPC transport for the Model Context Protocol"** (#195), and agent-to-agent calls go through a **"managed A2A 0.3.0 (HTTP+JSON) proxy"** with **"least-privilege IAM"** (#224).
- Treat gateway configuration as a versioned artifact, not console state. The corpus declares a coding agent as **"three AX manifests (a Workspace, a Gateway, and a Task)"** and runs the same manifests from a laptop to Kubernetes (#230).
- Use the gateway as the asset boundary too: a server becomes a reviewed, reachable tool, not a shadow endpoint. The fix for **"sprawling identity permissions where employees connect … MCP servers … straight into mission-critical environments"** is **"continuous vetting, risk assessment, and governance of skills, plugins, MCP servers"** (#181).

Corpus evidence that a boundary is the production control: the AWS case routes people *and* agents through one identity-aware MCP gateway with per-action attribution (#37); AgentCore makes the policy decision outside the agent's code (#54) from authored rules (#85); Google's Agent Gateway applies tool-level policy to MCP servers (#132); LangSmith Tool Gateway handles credentials, identity, and access for every tool call (#151). These are all *enforcement at one boundary, outside the agent*.

## Alternatives considered

| Option | Pros | Cons |
|--------|------|------|
| Direct agent-to-server connections (no gateway) | Fewest hops; no new component to run | N×M enforcement points; no single audit or policy point; every new server re-points every agent; shadow endpoints have no boundary (#181) |
| Classic API gateway (quotas, caching, managed endpoints) only | Reuses a platform the enterprise already owns; Apigee X adds MCP endpoints and token-aware quotas (#194) | Governs request volume, not *which agent called which tool on whose behalf*; no per-tool, per-caller policy; no tool-call audit |
| Per-agent policy (each agent enforces its own scope) | No new hop; scope travels with the agent | Policy in the caller is bypassable by construction; the decision is inside the component under attack (the anti-pattern #54 replaces) |
| Vendor-native gateway in one runtime's control plane | Deep integration with that runtime's agents and registry (#132) | Portability risk: agents outside the runtime become second-class; three vendor control planes plus an incumbent are already in this corpus |
| Per-server identity and policy, no gateway | Each server owns its resource check | Still N×M; no unified discovery (#229); no fleet-wide audit; a new agent needs every server updated |
| **One MCP gateway fronting many servers, agent stays a caller (this ADR)** | Single identity/policy/audit point; tool-level policy; composes with W29/W30; protocol-shaped on both sides | New single point of failure and latency hop; only governs traffic that goes through it; policy authoring and gateway operations become a program |
| Gateway plus a service mesh only | Covers L4 network reachability and mTLS | Mesh governs transport, not *which tool*; #132 places tool-level policy at Layer 7 (its ambient networking reaches "from Layer 4 to Layer 7") |

## When NOT to use

- There is one server and one agent, and the server already enforces that caller's identity at the resource. A gateway adds a hop and an asset to operate for no new decision.
- Your only requirement is quotas, caching, and managed MCP endpoints. An incumbent API gateway may already cover it (#194) — a new agent-specific gateway earns its place only when *agent identity + per-tool policy + tool-call audit* are the requirements.
- You cannot make the gateway the only path. If a hundred servers stay directly reachable, you have built a governed bypass, not a boundary (#181).
- There is no enforcing layer behind the gateway to point at. A policy the gateway names but no resource honours is a description, not a control.
- You cannot attribute or observe the gateway's decisions. Without per-call records, you cannot tell a working boundary from one that denies legitimate calls.
- The latency budget cannot absorb a per-call authorization hop and the resource already enforces the caller's role.

## Consequences

### Positive

- One place decides and logs "which agent, which tool, on whose behalf" — the audit line W30's principal was minted for (#37).
- W29's scopes and W30's identities become enforceable in one layer instead of N×M agent/server pairs (#54).
- Tool-level policy becomes possible: governing the tool, not just the request count (#132).
- The agent stays a caller, so the client stays interchangeable — the property MCP exists for (#177, #224).
- The write-approval gate (w24) and the audit record live on the same path (#194, #202).
- A new server is onboarded once at the gateway, not re-pointed in every agent; a new agent is registered once, not taught to every server (#181).

### Negative / risks

- The gateway is a new single point of failure and a new latency hop. It is on the critical path of every tool call (#37).
- A central gateway only governs traffic that goes through it. Reachable direct endpoints make it a well-governed bypass beside an ungoverned one (#181).
- "Gateway" is overloaded. An agent-tool entry (#151), a model-access entry (#30), a GKE control plane (#132), and an API-management upgrade (#194) are not the same product; comparing them by name is a mistake.
- Policy authoring is a program, not a setting. Per-tool, per-caller rules need owners, review, and a test path (#85).
- A vendor-native gateway can quietly become the lock-in the protocol exists to avoid: it can front one runtime's agents well and everything outside it poorly (#132, #194).
- Identity tells you *who* called, not whether *this action* was safe. The gateway bounds reach; it does not authorize business impact (W29).

## Failure modes

- **Primary:** Direct server-to-agent connections left in place. The gateway governs the traffic that goes through it and nothing else; a shadow server stays reachable and unreviewed (#181). Mitigate by making the gateway the only path — network rules and credential scope, not convention.
- **Boundary in the caller:** Policy is expressed in each agent's config "for now," so the decision lives inside the component under attack. Mitigate by moving the allow/deny call to the gateway, outside the agent's code (#54).
- **Quotas mistaken for governance:** A classic API gateway is adopted and counted as an MCP gateway. Request counts are governed; the tool and the caller are not. Mitigate by requiring per-tool, per-caller policy and a tool-call audit record before calling it done (#194, #132).
- **Gateway as single point of failure:** One gateway serves every call; its outage stops every tool path. Mitigate by rehearsing failure, sizing the entry, and defining a degraded mode — and by not inventing an SLO the corpus does not give.
- **Opaque denials:** A correct policy denies a legitimate call and the agent retries blindly. Mitigate with a denial metric and an error shape the agent can read (W29).
- **Policy drift:** The gateway's rules and the resource's own checks diverge; the stricter one silently wins. Mitigate by owning the policy in one place and testing it against the real path (#85).
- **Onboarding without review:** A server is attached to the gateway because attaching is easy, not because it was assessed. Mitigate by treating gateway attachment as the review gate, with continuous vetting (#181).
- **False confidence:** "Every call goes through the gateway" stands in for "we decided what each caller may do." Mitigate by pairing the boundary with W29 scopes and authored policy (#85).

## Security notes

- Enforce at the boundary, outside the agent: the gateway decides, the agent calls (#54).
- Make the gateway the only path; a reachable direct endpoint is an ungoverned bypass (#181).
- Present the caller's principal at the gateway; never a shared service credential (#37, W30).
- Prefer short-lived, revocable credentials obtained by client-credentials exchange over a static tool key in agent config (#30).
- Author policy per tool and per caller; translate the rules the business already writes into validated policy (#85, #132).
- Screen hostile input at the same boundary where the platform supports it — Model Armor prompt-injection screening sits with tool-level policy under one control plane (#132, #194).
- Keep human approval on the write path at the boundary: **"human approval hooks on every write"** (#194).
- Emit the audit record at the gateway for every call: caller, tool, decision, session (#37).
- Treat server onboarding as a permission grant, not a wiring task; vet continuously (#181).
- Assume the boundary's blast radius is **"every unverified connection it's allowed to trust"** — the surface an attacker expands through (#181).
- Do not treat a preview product as a committed control plane: #151 is Public Beta and #132 has pieces "in preview" and "in gated preview."

## Cost / latency (order of magnitude)

- Mock mode: pennies per thousand runs on a laptop; use for pedagogy only.
- Managed cloud: dominated by model tokens plus a per-call gateway step (auth, policy, route). Add one hop to every tool call — measure in staging.
- The gateway is a new always-on component. Entry capacity, policy authoring, and server onboarding are recurring line items, not one-time setup.
- Sources name the mechanisms (identity-aware entry #37; client-credentials machine identity #30; tool-level policy #132) and publish no cost, throughput, or added-latency numbers. Treat both as unverified; budget for a per-call hop and a policy-authoring cadence until measured.

## Research grounding

- Shared, identity-aware MCP gateway fronting enterprise systems for people and agents, every action attributable to a named identity (brief #37)
- Per-agent short-lived, revocable machine identity and governed model access through gateway inference targets, OAuth 2.0 client credentials grant (brief #30)
- Policy makes the final allow or deny decision outside the agent's code; third-party guardrails on prompts, responses, and tool interactions (brief #54)
- Natural-language rules translated into validated policies inside the coding agent (brief #85)
- Agent Gateway: unified agent identities, Agent Registry integration, Model Armor prompt-injection screening, Layer 7 tool-level policies for GKE-hosted agents and MCP servers (brief #132)
- LangSmith Tool Gateway (Public Beta) handles credentials, identity, and access for every agent tool call, with policies, approvals, and traces (brief #151)
- Apigee X: token-aware quotas, semantic caching, Model Armor checks, managed MCP endpoints on one platform, replacing a separate gateway beside Apigee Edge (brief #194)
- Human approval hooks on every write; five configurable MCP backends; live database queries in place (brief #194)
- Agent supply chain and identity sprawl — MCP servers connected straight into mission-critical environments; continuous vetting and governance of skills, plugins, and MCP servers (brief #181)
- One entry boundary IAM guardrail and semantic router serving operations teams and IDE coding agents (brief #217)
- Agent discovery federated with verifiable trust across domains (brief #229)
- Managed A2A 0.3.0 (HTTP+JSON) proxy with least-privilege IAM (brief #224)
- Fully managed remote MCP server; gRPC transport for MCP (brief #195)
- MCP client interchangeability — Claude Code, Google Antigravity, OpenAI Codex (brief #177)
- Agent plans changes for an operator to approve (brief #202)
- Gateway declared as a versioned manifest alongside Workspace and Task (brief #230)

## Open questions

- **No throughput, latency, or SLO numbers for a central gateway.** #37 gives adoption ("nearly 6,500 people and a growing number of AI agents") but no request rate, added latency, or failure-mode data for the single-entry design. **Open question** — do not invent numbers.
- **How is per-tool authorization actually expressed at the gateway?** #132 names "Layer 7 tool-level policies" and #37 names "every action attributable to a named identity," but the corpus does not show the policy form that maps a given agent principal to a given tool — IAM, a gateway rule set, or a policy document (cf. #85 Dogwood). **Open question.**
- **Is there a corpus-backed way to discover and close shadow MCP servers?** #181 names the exposure and the need for "continuous vetting … of skills, plugins, MCP servers" but describes no discovery mechanism. **Open question.**
- **The MCP protocol side is under-cited.** The `mcp-blog` source produced no in-window entry and no `modelcontextprotocol.io` URL is corpus-backed here, so the gateway's protocol semantics (transports, auth binding, capability negotiation) are **Open question** until a same-session spec fetch.
- **Preview vs GA for the named gateways.** #151 is Public Beta; #132 has pieces "in preview" and "in gated preview." #37/#30 read as production customer stories but the corpus does not state the gateway's GA status. **Open question** — treat each product's maturity per its own post.
- **The mapping focus is "Gateway patterns," not a named product pair.** Unlike w11's *AgentCore Gateway vs APIM MCP*, the corpus offers no matched pair to compare; everything above maps to the entries listed in the brief. **Open question** for the cloud-mapping skill.
- **Does the corpus support a "gateway as the only path" mechanism end-to-end?** The exposure is named (#181) and network reachability is a known control (W29's segmentation), but no corpus entry shows the enforcement that *closes* direct MCP paths. Keep the Acme increment scoped to "one governed entry + per-call audit," and treat bypass closure as a follow-on.

## Decision summary

Front Acme's MCP servers with one governed gateway, attach identity, policy, and audit at that boundary, and keep the agent a caller. Present the W30 principal at the gateway, mint unattended credentials by client-credentials exchange instead of a static key, express the W29 scope as per-tool policy authored from the rules the business already writes, and emit the audit record — caller, tool, decision, session — on every call. Keep the write-approval gate (w24) on the same path. Make the gateway the only path, or it is a well-governed bypass beside an ungoverned one. Do not present a quota-and-caching API gateway as an MCP gateway, do not present preview products as committed control planes, and do not claim an added-latency or throughput figure the corpus does not publish.
