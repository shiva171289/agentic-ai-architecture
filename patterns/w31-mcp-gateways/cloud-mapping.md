# Cloud mapping — MCP gateways (w31)

**Focus:** Gateway patterns. This week maps how each cloud **fronts many MCP servers with one governed entry** — a boundary that decides identity, per-tool policy, and audit, and keeps the agent a caller.

> **Mapping focus caveat.** The calendar names the generic theme *"Gateway patterns"*, not a matched product pair (unlike w11's *AgentCore Gateway vs APIM MCP*). The corpus window (2026-12-18 → 2027-01-01) is **AWS- and Google-heavy**: it names an Amazon Bedrock AgentCore MCP gateway (#37), a Google Agent Gateway (#132), LangSmith Tool Gateway (#151), and Apigee X managed MCP endpoints (#194). **No Azure entry names an MCP gateway this window**, so the Azure column below is an *assembly* from generic, verifiable services — treat it as an **Open question** until confirmed in Microsoft Learn.

## Cloud-agnostic core

An MCP gateway needs eight cloud-agnostic capabilities. They hold on any platform:

1. **One governed entry boundary in front of the servers** — agents and people reach every tool through the gateway; the gateway, not each server and not each agent, decides access (#37).
2. **The caller's principal presented at the boundary** — a person's or an agent's identity (W30) is resolved at the gateway, not in the agent (#37).
3. **Per-tool, per-caller policy decided outside the agent** — "which agent, called which tool, on whose behalf", enforced at Layer 7, not per request count (#54, #132).
4. **Policy authored from the rules the business already writes** — natural-language rules compiled into validated policy (#85).
5. **Unattended credentials minted at the boundary** — a short-lived, revocable machine identity by OAuth 2.0 client-credentials exchange; no static tool key in agent config (#30).
6. **An audit record on every call** — caller, tool, decision, session (#37).
7. **The gateway as the only path** — direct server-to-agent connections closed by network and credential scope, or the boundary is decorative (#181, W29 segmentation).
8. **Gateway configuration as a versioned artifact** — declared and portable, not console state (#230).

Only the service names change. The logic — present the principal, decide per tool at the boundary, mint the credential there, log the outcome — is identical on both clouds. The **enforcing boundary is what makes it a control**; a gateway the traffic can route around governs nothing.

## AWS

| Component | Service | Notes |
|-----------|---------|-------|
| Entry boundary | Amazon Bedrock AgentCore gateway | A shared, identity-aware MCP gateway fronting enterprise systems "like Jira, GitHub, and Splunk" for people and agents (#37) |
| Caller identity | AgentCore identity (Okta-authenticated in the flagship case) | "Every action attributable to a named identity" — the direct continuation of W30 (#37) |
| Per-tool policy | AgentCore Policy (Dogwood rules) | Makes the final allow/deny decision "outside the agent's code" (#54); authored from natural-language rules (#85) |
| Unattended credential | AgentCore gateway inference targets, OAuth 2.0 client-credentials grant | Per-agent "short-lived, revocable machine identity" — no static key in config (#30) |
| Model access through the boundary | AgentCore gateway inference targets | Governed model access for unattended agents on the same construct (#30) |
| Audit record | AgentCore gateway / CloudTrail | Caller, tool, decision, session per call (#37) |
| Direct path closure | VPC rules / security groups + credential scope | The shadow-server exposure the boundary must close (#181); W29 segmentation |
| Discovery | AgentCore gateway targets + Agent Registry | Server onboarding as a reviewed asset, not a wiring task (#181) |
| Versioned configuration | gateway declared as an artifact | The "three AX manifests (Workspace, Gateway, Task)" idea is Google's; flag as portable, not AWS-native (#230) |

### AWS diagram notes

People and agents → one identity-aware **AgentCore MCP gateway** → the caller's principal is resolved → **AgentCore Policy** decides per tool, outside the agent → an OAuth 2.0 client-credentials exchange mints a short-lived machine identity for unattended agents → the gateway routes to the fronted MCP server → CloudTrail records caller, tool, decision, and session. Direct server endpoints are closed by network and credential scope. **Verify current service names and the Gateway/Policy APIs in AWS documentation.**

## Azure

| Component | Service | Notes |
|-----------|---------|-------|
| Entry boundary | Azure API Management (APIM) with managed MCP endpoints | The incumbent-API-gateway position; the corpus shows the pattern on Apigee X (#194), **not** a named Azure gateway — **Open question**, verify in Microsoft Learn |
| Caller identity | Entra managed identity / service principal per agent | The W30 principal presented at the boundary |
| Per-tool policy | APIM policy / Azure Policy | Authorize the tool call at the boundary, outside the agent |
| Unattended credential | Entra token service, OAuth 2.0 client-credentials | Short-lived token for the caller's own identity; no standing tool secret |
| Audit record | Application Insights + Entra sign-in logs | Caller, tool, decision, session per call |
| Direct path closure | Private endpoints / NSG + credential scope | The Azure equivalent of segmentation; closes the direct path |
| Discovery | APIM API/MCP catalog | Server onboarding as a reviewed asset |
| Versioned configuration | APIM policy as code | Declared and portable |

### Azure diagram notes

APIM at the boundary → each caller presents its **own** Entra managed identity → per-tool APIM policy decides at the boundary → an Entra token-service client-credentials exchange supplies the unattended credential → APIM routes to the fronted MCP server → Application Insights and Entra sign-in logs record caller, tool, decision, and session. Direct endpoints stay closed by private endpoints and credential scope. **Verify current service names and APIM MCP support in Microsoft Learn.**

## Comparison

| Dimension | AWS | Azure |
|-----------|-----|-------|
| Managed MCP gateway | Amazon Bedrock AgentCore gateway (#37) | **Open** — no Azure entry this window; APIM is an assembly |
| Policy decision outside the agent | AgentCore Policy / Dogwood (#54, #85) | APIM policy / Azure Policy |
| Per-tool, per-caller policy | Named ("every action attributable") (#37) | Assembly (APIM route/policy) |
| Unattended credential | OAuth 2.0 client credentials, gateway inference targets (#30) | Entra token service, client credentials |
| Audit record | CloudTrail (#37) | Application Insights + Entra sign-in logs |
| Direct path closure | VPC/security groups + credential scope | Private endpoints/NSG + credential scope |
| Protocol-shaped boundary | MCP on both sides (#37, #195) | MCP endpoints via APIM (#194 pattern) |
| Typical lock-in | High (AgentCore, IAM, CloudTrail) | Medium (APIM, Entra) |

## Indicative cost (1,000 runs)

Assumptions: about six model calls per multi-agent ticket, one gateway authorization step and one credential mint per tool call, and one audit write per call. Mock mode is near-zero. Managed-cloud figures are order-of-magnitude only.

| Cloud | Est. USD | Note |
|-------|----------|------|
| AWS | Order of $5–25 | Dominated by model tokens plus a per-call gateway step (auth, policy, route); no published AgentCore gateway price |
| Azure | Order of $5–25 | Same shape; watch cross-service cost reporting for the APIM hop and the token exchange |

Sources name the mechanisms (identity-aware entry #37; client-credentials machine identity #30; tool-level policy #132) and publish **no** cost, throughput, or added-latency numbers. Treat both figures as unverified; budget for a per-call hop and a policy-authoring cadence until measured.

## Portability notes

- The contract — present a principal, decide per tool at the boundary, mint the credential there, log the outcome — is plain and moves between clouds unchanged.
- The **boundary is the most portable idea and the least portable implementation**: "one entry in front of many servers" is universal, but the enforcing product (AgentCore gateway vs APIM) is cloud-specific.
- The **audit schema** is the least portable *shape*: decide the line ("which caller, which tool, this session") once and map both clouds onto it — this is what the gateway emits as the W34 span root.
- **"Gateway" is overloaded** across the corpus: an agent-tool entry (#151), a model-access entry (#30), a GKE control plane (#132), and an API-management upgrade (#194) are not the same product. Keep the boundary protocol-shaped (MCP on both sides) so the client stays interchangeable (#177, #224).
- Identity bounds *reach*, not *business impact*; the gateway does not replace the W29 scope or the approval gate (W24).

## Deprecated / rename flags

- **Do not cite a named Azure MCP gateway from this corpus window.** No Azure entry names one; the Azure column is an assembly from generic services and must be verified in Microsoft Learn.
- The corpus's named gateways are **Public Beta or preview** (#151 Public Beta; #132 pieces "in preview" and "in gated preview"). Treat each product's maturity per its own post; do not present a preview product as a committed control plane.
- **The MCP protocol side is under-cited**: no `modelcontextprotocol.io` URL is corpus-backed this window, so transport and auth-binding details are an **Open question** until a same-session spec fetch.
- Every claim here is order-of-magnitude and dated **2027-01-01**.
