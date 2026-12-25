---
title: "Agent identity: give every agent its own principal"
description: "Agent identity: give every agent its own non-human principal, authenticate it with short-lived keyless credentials, and make it the audit actor on every call."
pubDate: 2026-12-25
patternWeek: w30
level: Production
acmeStage: w30
readMinutes: 11
spineLayers: "3,4"
---

# Agent identity: give every agent its own principal

Last week we scoped *what* each agent may do. This week asks the prior question: **who is the agent when it acts?** A scope is only enforceable if the resource can tell *which* agent is calling. A shared execution role cannot — so every log line says "the platform did it", and no denial is attributable to a caller.

## TLDR

- Give each agent its own **non-human principal** — a distinct identity per agent, not a shared execution role.
- Authenticate with **short-lived, federated, keyless credentials**. Prefer workload-identity federation over a static API key in config.
- Make that principal the **audit actor** on every call: which agent acted, on whose behalf, this session.
- Bind the credential's *duration*, not only its breadth — and make it revocable without redeploying the agent.
- An identity is only useful if a relying party trusts it. Budget for re-pointing the resources, not just for minting principals.

## What you will learn

- Why a shared execution role collapses attribution, and what a per-agent principal fixes.
- How keyless federation (workload identity federation, token exchange) replaces the static API key.
- Where the audit actor comes from, and why "who acted" is not the same question as "was this action safe".
- How to keep the identity provider from becoming a silent single point of failure.
- How to implement and test the pattern on Acme's support-automation fleet.

## Concepts

| Term | Plain explanation | Why it matters |
|------|-------------------|----------------|
| **Principal** | An entity that can act in a system — a user, a service, or here, one agent. | A distinct principal per agent is what makes a call attributable. |
| **Workload identity federation (WIF)** | A way for a workload to obtain a short-lived token by presenting an identity the platform already trusts, instead of a stored secret. | Removes the long-lived key from agent config. |
| **Short-lived credential** | A token that expires on its own after a bounded time. | Limits the blast radius if it leaks, and forces just-in-time issuing. |
| **Audit actor** | The identity recorded in the log when an action runs. | "The platform did it" is not an audit trail; a named actor is. |
| **Identity registry** | A system that tracks principals, their owners, and their expiry. | Without one, per-agent identity becomes identity sprawl. |
| **Relying party** | The resource that validates the agent's principal before it acts. | The identity is only a control where a resource enforces it. |

## Prerequisites

- **w29 — Least-privilege tools:** scopes *what* each agent may do. W30 names *who* the agent is, so w29's scopes have a caller to bind to.
- **w28 — Prompt-injection defense:** stops hostile input at the boundary. W30 is the identity layer behind that boundary.
- **w24 — Human-in-the-loop:** writes still pass an approval gate for high-value actions.
- **w15 — Supervisor pattern:** the routing layer whose specialists now each get their own identity.
- **w10 — Tool calling:** the typed tool surface the identity is carried across.

## Context

Acme Manufacturing runs a support-automation system with specialist agents: a supervisor, and policy, logistics, and refund agents, all over one shared tool surface. Until now they called tools under a single broad execution role. That is the problem in one sentence: a shared role collapses every agent into one identity, so the audit log cannot name the actor, and w29's per-agent scopes have no caller to bind to.

Four constraints shape the decision:

- **Latency.** Obtaining or refreshing an agent credential must not break the p95 (95th-percentile) budget for tier-1 replies.
- **Cost.** Every identity, token exchange, and federation hop must be attributable in traces.
- **Compliance.** Every tool call must record which agent acted, on whose behalf, this session.
- **Governance.** This week names the principal and the audit actor; it does not widen access. Writes stay behind the w24 approval gate.

## Pattern

Think of a badge system in a secure building. Nobody hands contractors a master key and asks them to "please only open the doors you need". Each person carries their own badge, valid for one shift, issued by a central desk, and every door swipe is logged against that badge. The identity is on the actor, not on the building.

Agent identity has three parts:

1. **Give each agent its own non-human principal.** A distinct identity per agent, not a shared execution role. Identity is attached to the actor, not to the deployment.
2. **Authenticate with short-lived, federated, keyless credentials.** Prefer workload-identity federation and token exchange over a static API key in the agent's config. Bind the credential's duration, not only its breadth.
3. **Make the principal the audit actor on every call.** Every tool call records which agent acted, on whose behalf, for this session. The credential is revocable without redeploying the agent.

The corpus converges on this shape. AWS CODA is the sharpest statement: "each engineer and agent receives short-lived credentials tied to its own identity" (#248). Google's machine-to-machine pattern gives the keyless mechanics — a two-layer Cloud IAM architecture and three keyless flows (Direct Google Identity, Direct Workload Identity Federation, and WIF with Service Account impersonation) "without relying on static keys" (#363). LangChain's Connections makes the *caller*, not a shared service account, the identity: agents "act with each caller's identity" via per-user OAuth (#128). The work exists because agents outran their controls: teams deploy "AI agents, service accounts, and model endpoints faster than they extend the identity and access controls they already apply to people" (#54).

## Architecture

The diagram in `diagram.mmd` walks the flow. A customer request enters the **supervisor agent**, which routes to a specialist (policy, logistics, or refund). Each specialist acts as its **own principal**. It does not hold a stored secret; instead, **workload identity federation** exchanges an identity the platform already trusts for a short-lived token minted by the **credential issuer**.

The specialist then calls its resource — the orders database, the policy store, the refund service — *as its own principal*. The resource is the relying party: it validates the token and applies the caller's scope (w29). Every verdict is written to the **audit log** as `actor`, `on_behalf_of`, and `session`. An **identity registry** tracks the principals and their expiry, and the issuer can revoke a principal independently of the agent's deployment.

The telling property is the actor field. If a refund is issued in error, the log names `acme.agent.refund` — not "the AI system". That is the attribute w34 (OpenTelemetry tracing) will carry into the trace.

## Scenario ladder

The full family of variants. Only this week's row is implemented now.

| Variant | When you need it | This week | Ships |
|---------|------------------|-----------|-------|
| Shared execution role for all agents | Never for attribution — one identity collapses every agent, so no denial names a caller | No | anti-pattern |
| Static API key per agent in config | You want a distinct caller but accept a long-lived secret to rotate and leak | No | anti-pattern |
| **Per-agent principal + short-lived keyless credential + audit actor** | Agents call a resource that must attribute each call to a caller, and a relying party will validate the principal | **Yes** | w30 |
| Per-caller OAuth instead of a service identity | The action is per-user and the platform trusts the human IdP (identity provider) that authenticates the caller | Partial (per-user path in the sample) | w30 |
| MCP gateway | A central tool gateway and policy enforcement | No | w31 |
| Offline evals | A golden set for the identity and audit claims | No | w32 |
| Online evals | Production regression sampling on denials and actor attribution | No | w33 |
| OTel tracing | Trace supervisor → tools, carrying the W30 actor attribute | No | w34 |
| Reliability and fallbacks | Degraded mode when the credential issuer or IdP is unavailable | No | w36 |

## When not to use

- **No relying party will validate the principal.** A unique credential every downstream tool ignores buys nothing but a longer rotation list.
- **One tool, one caller, already scoped at the resource.** Scoping adds principals without adding a control.
- **The path must be fully deterministic.** A fixed service credential used by a rules engine is fine; an autonomous agent making scoped calls is the case that needs this.
- **You cannot inventory or expire identities.** A fleet that mints a principal per agent, version, and experiment — and never deprovisions — has only added dormant credentials (#8).
- **You cannot absorb the identity provider as a dependency.** Keyless federation fails closed when the IdP (identity provider) or a token audience is unavailable.

## Try it

The Acme increment this week gives each specialist its own principal and an audit actor per call.

1. Change to the Acme support directory: `cd projects/acme-support`.
2. Open `core/identity.py`. Read `AGENT_PRINCIPALS`: each specialist maps to a distinct principal.
3. Run the identity suite: `uv run pytest tests/test_identity.py`.
4. Note the tests that prove the boundary: distinct principals per agent, a keyless short-lived credential, revocation, and per-agent attribution.
5. Run the whole suite: `uv run pytest`.

Everything runs in mock mode — no API keys. The stage is tagged `stage-w30` and logged in `projects/acme-support/STAGES.md`.

## Architect's notebook

| Field | Notes |
|-------|-------|
| Decision | A distinct non-human principal per agent, authenticated by keyless short-lived federation, recorded as the audit actor on every call |
| Rejected alternative | One shared execution role, or a static API key per agent in config |
| Top failure mode | Identity with no relying party — unique credentials every downstream tool ignores |
| Cost hint | Mock mode is near-zero; managed cloud is dominated by model tokens plus a per-call federation step (order of magnitude, unverified) |
| NFRs | Latency (refresh inside the p95 budget), security (blast radius), audit (per-caller attribution), availability (IdP/dependency monitored) |

## Reference implementation

- Pattern sample: `patterns/w30-agent-identity/code/README.md` — per-agent principals, a keyless credential issuer, an audit log, and a refresh-resilient token cache.
- Acme spine: `projects/acme-support/core/identity.py` — the per-agent principal and audit actor for the specialists.

## AWS

- **Per-agent identity:** one IAM role or principal per agent — "each engineer and agent receives short-lived credentials tied to its own identity" (#248).
- **Keyless federation:** an IAM OIDC (OpenID Connect) identity provider plus AWS STS (Security Token Service, `AssumeRoleWithWebIdentity`) to mint a token without a static key (the WIF pattern, #363).
- **Short-lived credentials:** STS temporary credentials, or IAM Cross Organization Delegation and Access (CODA) for time-bound, revocable grants (#248).
- **Audit actor:** CloudTrail records "the provider, the delegation, and the person or agent for each session" (#248).
- **Lifecycle:** IAM Access Analyzer plus a registry — credentials are part of "agent sprawl" (#8).
- **Refresh resilience:** AWS SDK credential providers keep using cached credentials when a refresh fails, then retry (#309).
- **Decision outside the agent:** AgentCore Policy makes the final allow/deny call outside the agent's code (#5). Verify current service names in AWS documentation.
- **Open question:** *AgentCore Identity* — a corpus-backed agent-identity product — has no source this window. Treat it as an open question, not a documented feature.

## Azure

- **Per-agent identity:** a Microsoft Entra managed identity or service principal per agent.
- **Keyless federation:** Entra workload identity federation (federated credentials) for token exchange without a standing secret.
- **Short-lived credentials:** the Entra token service (OAuth2/OIDC) with Azure Key Vault holding no long-lived agent secret.
- **Per-caller identity:** the Entra OAuth2 on-behalf-of flow, so the agent acts with the caller's identity (#128).
- **Audit actor:** Application Insights and Entra sign-in logs record the actor and session per call.
- **Lifecycle:** Entra access reviews to remove unused principals.
- **Open question:** *Entra Agent ID* — a corpus-backed agent-identity product — has no source this window. Treat the Azure column as an assembly and verify in Microsoft Learn.

## Production checklist

- [ ] Each agent runs under its own principal, not a shared execution role.
- [ ] Credentials are issued by federation, not a static key in config.
- [ ] Credentials are short-lived and revocable independent of the agent's deployment.
- [ ] Every call logs which agent acted, on whose behalf, this session.
- [ ] A relying party validates the agent's principal before it acts.
- [ ] An identity registry inventories principals and their expiry.
- [ ] The identity provider is monitored as a dependency (an SLO — service-level objective — with failure rehearsed).
- [ ] Refresh is resilient: cache-on-failure, delayed retry, automatic recovery.

## Next week

**w31 — MCP (Model Context Protocol) gateways:** a central tool gateway and policy enforcement — where a per-agent principal is checked at one choke point instead of many.

## Further reading

- AWS: AWS IAM Cross Organization Delegation and Access (CODA) — short-lived, revocable credentials per identity (#248).
- Google: securing machine-to-machine access to Gemini Enterprise agents — three keyless WIF flows (#363).
- LangChain: Connections — managed credentials and per-caller identity (#128).
- AWS: your AI risk could be a disguised HCLS access-control problem — non-human identities lag human controls (#54).
- Google Cloud: Cloud CISO perspectives — identity compromise underpinned 83% of intrusions (#95).
- AWS: agent sprawl — registry and lifecycle controls for a growing agent fleet (#8).

## Disclaimer

Views and examples are my own, for learning purposes, and do not represent my employer.
