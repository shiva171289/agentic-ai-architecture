# Cloud mapping — Agent identity (w30)

**Focus:** Service principal + audit actor. This week maps how each cloud **gives an agent an identity** — a distinct non-human principal, a keyless short-lived credential, and an audit actor recorded on every call.

> **Mapping focus caveat.** The calendar names *AgentCore Identity vs Entra Agent ID*. **Neither product appears in the 2026-12-11 → 2026-12-25 corpus** (a scan for "AgentCore Identity", "Entra Agent ID", "workload identity", "service principal", "SPIFFE", "mTLS" returned zero entries). Everything below is adjacent evidence — AgentCore *policy* (#5, #38), WIF (#363), CODA (#248) — or a generic service name to verify in the vendor docs. Treat the vendor-vs-vendor comparison as an **Open question**, not a corpus-backed claim.

## Cloud-agnostic core

Agent identity needs seven cloud-agnostic capabilities. They hold on any platform:

1. **A distinct non-human principal per agent** — each agent is its own identity, not one shared execution role.
2. **Keyless federation** — a workload identity the platform already trusts is exchanged for a token; no long-lived key sits in agent config.
3. **Short-lived, revocable credentials** — the credential's *duration* is bound, not only its breadth, and it can be revoked without redeploying the agent.
4. **An audit actor on every call** — which agent acted, on whose behalf, this session.
5. **Per-caller identity where the action is per-user** — the agent acts with the caller's identity, not a shared service credential.
6. **An identity registry and lifecycle** — principals are inventoried, reviewed, and deprovisioned.
7. **Refresh resilience** — a transient credential-refresh failure does not halt the agent.

The pattern logic (mint a principal, federate keylessly, expire and revoke it, log the actor) is identical on both clouds. Only the service names change, and the **identity provider is what makes it enforceable** — a unique credential every relying party ignores is only a longer rotation list.

## AWS

| Component | Service | Notes |
|-----------|---------|-------|
| Per-agent identity | AWS IAM role / principal per agent | One principal per agent, not a shared execution role — "each engineer and agent receives short-lived credentials tied to its own identity" (#248) |
| Keyless federation | IAM OIDC (OpenID Connect) identity provider + AWS STS (Security Token Service) (`AssumeRoleWithWebIdentity`) | Exchange a trusted workload identity for a token "without relying on static keys" — mirror of the WIF pattern (#363). Verify the current API in AWS docs |
| Short-lived credentials | AWS STS temporary credentials / IAM Cross Organization Delegation and Access (CODA) | Time-bound and revocable from the console at any time (#248) |
| Per-caller identity | Cognito / IAM Identity Center | Agents "act with each caller's identity" via per-user OAuth (#128); Identity Center federates up to three external IdPs (#272) |
| Audit actor | AWS CloudTrail | Records "the provider, the delegation, and the person or agent for each session" (#248) |
| Identity inventory / lifecycle | IAM Access Analyzer + a registry | Credentials are part of "agent sprawl"; the fix set is a registry, runtime guardrails, and lifecycle controls (#8) |
| Refresh resilience | AWS SDK credential providers | "Keep using cached credentials when a refresh attempt fails, retry with a delay" (#309) |
| Policy decision (outside the agent) | Bedrock AgentCore Policy | Makes the final allow/deny decision outside the agent's code (#5, #38) — the sibling of identity |

### AWS diagram notes

Request → each agent under its **own** IAM principal → workload-identity federation exchanges the trusted identity for a short-lived STS token (no static key) → proposed tool call → AgentCore Policy decides → tool → CloudTrail records the actor, the delegation, and the session → IAM Access Analyzer feeds the inventory/deprovision loop. **Verify current service names and the federation API in AWS documentation.**

## Azure

| Component | Service | Notes |
|-----------|---------|-------|
| Per-agent identity | Microsoft Entra ID managed identity / service principal per agent | One identity per agent; attached to the actor, not the deployment |
| Keyless federation | Entra workload identity federation (federated credentials) | Exchange a trusted workload identity for a token; no standing secret. **Verify the current feature name in Microsoft Learn** |
| Short-lived credentials | Entra token service (OAuth2/OIDC) + Azure Key Vault | Tokens with a bounded lifetime; Key Vault holds no long-lived agent secret |
| Per-caller identity | Entra ID + OAuth2 on-behalf-of flow | The agent acts with the caller's identity where the action is per-user (#128) |
| Audit actor | Azure Monitor / Application Insights + Entra sign-in logs | Caller, principal, and session per call |
| Identity inventory / lifecycle | Entra access reviews | Review and remove unused principals — the deprovision path |
| Refresh resilience | Azure Identity SDK credential chain | Cached-token fallback and delayed retry (pattern mirrored from #309) |
| Policy decision (outside the agent) | Azure Policy + APIM policy | Authorize the proposed call at the boundary |

### Azure diagram notes

APIM at the boundary → each agent under its **own** Entra managed identity → workload identity federation exchanges a trusted identity for a short-lived Entra token → proposed tool call → Azure Policy / APIM policy decides → tool → Application Insights and Entra sign-in logs record the actor and session → Entra access reviews feed the lifecycle loop. **Verify current service names in Microsoft Learn.**

## Comparison

| Dimension | AWS | Azure |
|-----------|-----|-------|
| Managed agent runtime | Bedrock AgentCore Runtime | Microsoft Foundry Agent Service |
| Per-agent identity | IAM role / principal per agent (#248) | Entra managed identity / service principal per agent |
| Keyless federation | IAM OIDC (OpenID Connect) provider + STS (WIF-style, #363) | Entra workload identity federation (federated credentials) |
| Per-caller identity | Cognito / IAM Identity Center (#128, #272) | Entra ID + OAuth2 on-behalf-of (#128) |
| Short-lived, revocable credentials | STS temporary credentials / CODA (#248) | Entra token service + Key Vault |
| Audit actor | CloudTrail (#248) | Application Insights + Entra sign-in logs |
| Identity inventory / lifecycle | IAM Access Analyzer + registry (#8) | Entra access reviews |
| Refresh resilience | AWS SDK credential providers (#309) | Azure Identity SDK credential chain |
| **AgentCore Identity** | **Open** — not in this corpus window | n/a |
| **Entra Agent ID** | n/a | **Open** — not in this corpus window |
| Typical lock-in | High (IAM, AgentCore, CloudTrail) | Medium (Entra, APIM, Foundry) |

## Indicative cost (1,000 runs)

Assumptions: about six model calls per multi-agent ticket, one token-mint or refresh per agent call, and one audit write per call. Mock mode is near-zero. Managed-cloud figures are order-of-magnitude only.

| Cloud | Est. USD | Note |
|-------|----------|------|
| AWS | Order of $5–25 | Dominated by model tokens plus a per-call federation step; no published AgentCore Identity price |
| Azure | Order of $5–25 | Same shape; watch cross-service cost reporting for the token exchange |

Sources name the mechanisms (short-lived, revocable credentials #248; keyless WIF #363) and publish **no** cost or latency numbers. Treat both figures as unverified; budget for a per-call federation step and an IdP (identity provider) availability dependency until measured.

## Portability notes

- The contract — mint a principal, federate keylessly, expire and revoke, log the actor — is plain data and moves between clouds unchanged.
- The **keyless exchange** is the most portable idea and the least portable implementation: the concept (exchange a trusted workload identity for a token) is universal, but the issuer (STS vs Entra token service) is cloud-specific.
- The **audit actor** is the least portable *schema*: decide the log line ("which agent, on whose behalf, this session") once and map both clouds onto it — this is the attribute w34 (OpenTelemetry tracing) will carry.
- The **identity registry** is application-owned and portable in design; keep principal names cloud-agnostic.
- Identity tells you *who* acted, not whether *this action* was safe — that stays with w29 (scopes) and policy (#5).

## Deprecated / rename flags

- **Do not cite an "AgentCore Identity" or "Entra Agent ID" feature from this corpus window.** Neither product appears in the 2026-12-11 → 2026-12-25 corpus; treat both columns as an assembly and verify in AWS documentation and Microsoft Learn.
- AWS "AgentCore" naming is young and moves quickly; confirm the current module names in AWS documentation.
- Microsoft Entra workload-identity-federation naming should be confirmed in Microsoft Learn.
- Every claim here is order-of-magnitude and dated **2026-12-25**.
