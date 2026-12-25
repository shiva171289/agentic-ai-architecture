# ADR — Agent identity

**Status:** proposed
**Week:** w30

## Context

Acme Support is in production hardening (Acme v3, w28–w39). W28 stopped hostile input at the boundary; W29 scoped *what* each specialist agent and tool may do. W30 asks the prior question: **who is the agent when it acts?**

Acme Support runs specialist agents (supervisor, policy, order, refund) over a shared tool surface (w15–w26). Until now they call tools under one broad execution role. W29 replaced that role with per-agent scopes — but a scope is only enforceable if the resource can tell *which* agent is calling. A shared execution role collapses every agent into one identity, so every audit log line says "the platform did it" and no denial can be attributed to a caller.

The problem is not a missing tool permission. It is that the agent has no identity of its own to carry into the call. A name that lands in the audit log — and a credential that expires — is the missing layer.

Constraints for Acme Support:

- Latency: obtaining or refreshing an agent credential must not break the p95 budget for tier-1 replies.
- Cost: every identity, token exchange, and federation hop must be attributable in traces.
- Compliance: every tool call must record which agent acted, on whose behalf, this session.
- Governance: this week names the principal and the audit actor; it does not widen access. Writes stay behind approval gates (w24).

The 2026-12-11 → 2026-12-25 corpus converges on one architecture: **an agent is a first-class non-human identity — its own principal, keyless/short-lived credentials, and a name that lands in the audit log.** AWS CODA states the model directly: "each engineer and agent receives short-lived credentials tied to its own identity," with CloudTrail recording "the provider, the delegation, and the person or agent for each session" and revocable at any time (#248). Google's machine-to-machine entry gives the keyless mechanics: a two-layer Cloud IAM architecture and three keyless flows — Direct Google Identity, Direct Workload Identity Federation (WIF), and WIF with Service Account impersonation — "without relying on static keys" (#363). LangChain's Connections makes the *caller*, not a shared service account, the identity: agents "act with each caller's identity" via per-user OAuth (#128). The work exists because agents outran their controls: HCLS teams deploy "AI agents, service accounts, and model endpoints faster than they extend the identity and access controls they already apply to people" (#54).

## Decision

We adopt **Agent identity** for this stage, with three parts:

1. **Give each agent its own non-human principal.** A distinct identity per agent, not a shared execution role. Identity is attached to the actor, not to the deployment.
2. **Authenticate the agent with short-lived, federated, keyless credentials.** Prefer workload-identity federation and token exchange over a static API key in the agent's config. Bind the credential's duration, not only its breadth.
3. **Make the principal the audit actor on every call.** Every tool call records which agent acted, on whose behalf, for this session. The credential is revocable without redeploying the agent.

Operational detail:

- Replace Acme's shared execution role with a distinct principal per specialist agent, so W29's per-agent scopes have a caller to bind to.
- Mint agent credentials by federation rather than configuration: a workload identity the platform (and each relying resource) already trusts, exchanged for a short-lived token (#363). No long-lived key in agent config.
- Carry the caller's identity where the action is per-user: agents act with "each caller's identity" via per-user OAuth rather than a shared service credential (#128).
- Emit the audit actor on every call: "which agent did this, on whose behalf, this session" (#248). This is the attribute W34 (OpenTelemetry tracing) will carry.
- Make credentials short-lived and revocable at the console, independent of the agent's lifecycle (#248).
- Handle refresh as a first-class path: a transient refresh failure must not halt the agent. Cache-on-failure, delayed retry, consistent refresh timing, automatic recovery (#309).
- Keep the decision outside the agent's code: identity names the actor, policy makes the allow/deny call (#5, #38). Identity and policy are the two halves of the outside-the-agent control plane.
- Treat credentials as an asset to inventory and expire, not a config detail. Agent sprawl is defined as uncontrolled growth of "agents, tools, prompts, **credentials**, and dependencies," and the fix is a registry, runtime guardrails, and lifecycle controls (#8).
- Federate the human IdPs the platform must trust first: per-caller identity (#128) requires the platform to trust the IdP that authenticates the caller (#272).

Corpus evidence that per-agent, keyless, auditable identity is the production control: CODA ties short-lived credentials to each identity and records the delegation and actor per session (#248); Google's M2M pattern removes static keys via three WIF flows (#363); LangChain Connections propagates per-caller identity (#128) and user-owned credentials (#126). These are all *identity attached to the actor, enforced outside the agent*.

## Alternatives considered

| Option | Pros | Cons |
|--------|------|------|
| Shared execution role for all agents | Simple; one credential to manage | Collapses all agents into one identity; no attribution; W29 scopes have no caller to bind to |
| Static API key per agent in config | Easy to hand out; no federation to build | Long-lived secret to rotate and leak; the anti-pattern #363 replaces; not revocable per session |
| Per-agent principal + short-lived federated credentials (this ADR) | Attribution in the audit log; keyless; revocable; composes with W29 | Federation/IdP becomes a hard dependency; more principals to inventory and deprovision |
| Per-caller OAuth instead of a service identity | Actions run as the real caller; strongest attribution | Requires trusting human IdPs (#272); heavier per-call flow |
| "AgentCore Identity vs Entra Agent ID" (calendar mapping focus) | Names the comparison readers expect | **Neither product appears in this corpus window** (#5/#38 are policy/guardrail, not identity; "Entra" is a SAML IdP name, #272). Treat as an Open question, not a supported claim |
| MFA / phishing-resistant auth for humans only | Addresses the dominant breach path (83%, #95) | Does not onboard non-human identities to the same controls; #54 is exactly that gap |

## When NOT to use

- There is no relying party that will validate the agent's principal. A unique credential every downstream tool ignores buys nothing but a longer rotation list.
- The agent has a single tool and a single caller, and the tool already enforces that caller's identity at the resource.
- The path must be fully deterministic — a fixed service credential used by a rules engine is fine; an autonomous agent making scoped calls is the case that needs this.
- You cannot inventory or expire identities. A fleet that mints a principal per agent, version, and experiment — and never deprovisions — has only added dormant credentials (#8, #143).
- The IdP is not a dependency you can absorb. Keyless federation fails closed when the IdP or a token audience is unavailable; if you cannot monitor and budget that dependency, you are trading secret sprawl for an availability risk.

## Consequences

### Positive

- Produces per-agent attribution: every tool call traces to an identity, usable in the W34 tracing work.
- Gives W29's per-agent scopes a caller to bind to — a scope with no identity is unenforceable.
- Removes the long-lived secret from agent config (federation instead of static keys, #363).
- Credentials expire and revoke independently of the agent's deployment (#248).
- Onboards non-human identities to the same controls as humans — the gap #54 names.

### Negative / risks

- Keyless federation re-centralizes trust in the identity provider. The IdP becomes a hard dependency on every agent call, and #272 shows IdP topologies are themselves in flux. Treat "agent identity depends on the IdP" as a new availability dependency to design and monitor.
- More principals to inventory, own, and revoke. Per-agent identity is a governance program with a deprovision path, not a one-time provisioning step (#8).
- Short-lived credentials imply frequent refresh. A rigid agent that halts on a transient refresh failure is an availability incident (#309).
- Identity tells you *who* acted, not whether *this action* was safe. It bounds reach; it does not authorize business impact — that is W29 and the approval gate.
- Per-agent identity is only useful where a relying party accepts it. Budget for re-pointing the *resources* at per-agent principals (#54), not just for minting principals.

## Failure modes

- **Primary:** A shared execution role left in place "for now." All agents collapse into one identity, the audit log cannot name the actor, and W29's scopes have no caller to bind to. Mitigate by minting a distinct principal per agent and removing the shared role.
- **Identity with no relying party:** Three agents each get a unique credential, but every downstream tool still accepts one over-broad "agent service account." The work bought attribution and nothing else. Mitigate by re-pointing each resource at per-agent principals (#54).
- **Static key in config:** Federation is skipped and a long-lived API key sits in agent config — the anti-pattern #363 replaces. Mitigate by requiring keyless WIF/token exchange and scanning config for standing secrets.
- **Identity sprawl:** Principals are minted per agent, per version, per experiment and never expired (#143). Mitigate with a registry and lifecycle controls (#8), and a deprovision path.
- **Refresh-failure outage:** A correct short-lived credential fails to refresh and the agent halts. Mitigate with cache-on-failure, delayed retry, and consistent refresh timing (#309).
- **IdP as silent single point of failure:** Keyless federation fails closed when the IdP or a token audience/scope is misconfigured. Mitigate by monitoring the IdP dependency as an SLO and rehearsing failure.
- **False confidence:** "Every agent has its own identity" stands in for "we decided what each identity may do." Mitigate by pairing identity (W30) with per-agent scopes (W29) and policy (#5).

## Security notes

- Attach identity to the actor, not the deployment: a distinct non-human principal per agent (#248).
- Prefer keyless federation over static secrets — WIF / token exchange, no long-lived key in config (#363).
- Emit the audit actor on every call; "which agent did this, on whose behalf, this session" is the log line to design for (#248).
- Make credentials short-lived and revocable independent of the agent's lifecycle (#248).
- Keep the allow/deny decision outside the agent's code — identity names the actor, policy makes the call (#5, #38).
- Inventory and expire identities as assets; a registry + lifecycle controls are the deprovision path (#8).
- Federate the human IdPs the platform must trust before per-caller identity can work (#272, #128).
- Assume identity compromise is the dominant breach path — it underpinned 83% of cloud and SaaS intrusions (#95) — and that agents widen the surface if not onboarded to the same controls (#54).
- Treat an agent's reach as "every unverified connection it's allowed to trust" (#143); identity is the surface an attacker expands through.
- Design for refresh: cache-on-failure, delayed retry, consistent timing, automatic recovery (#309).

## Cost / latency (order of magnitude)

- Mock mode: pennies per thousand runs on a laptop; use for pedagogy only.
- Managed cloud: dominated by model tokens plus a token-exchange step per call. Federation/impersonation adds a hop — measure in staging.
- Building and maintaining identities is an ongoing cost, not a one-time one. The inventory, review, and deprovision loop is the recurring line item.
- Sources name the mechanisms (short-lived, revocable credentials #248; keyless WIF #363) and publish no cost or latency numbers. Treat both as unverified; budget for a per-call federation step and an IdP availability dependency until measured.

## Research grounding

- Per-agent short-lived credentials and per-session audit attribution — CloudTrail records "the provider, the delegation, and the person or agent"; revocable at any time (brief #248)
- Keyless machine-to-machine identity — two-layer Cloud IAM; Direct Google Identity, WIF, and WIF with Service Account impersonation "without relying on static keys" (brief #363)
- Per-caller identity via per-user OAuth — agents "act with each caller's identity" (brief #128); user-owned credentials (brief #126)
- Non-human identities not onboarded to human controls; point existing services at them (brief #54)
- Identity compromise underpinned 83% of cloud and SaaS intrusions; phishing-resistant MFA (brief #95)
- Agent sprawl includes credentials; registry + runtime guardrails + lifecycle controls (brief #8)
- Identity sprawl as blast radius — reach "isn't defined by its model; it's defined by every unverified connection it's allowed to trust" (brief #143)
- Federating human IdPs (up to three external IdPs per instance) as a prerequisite for per-caller identity (brief #272)
- Credential refresh resilience — cache-on-failure, delayed retry, consistent timing, automatic recovery (brief #309)
- Policy decision outside the agent's code (brief #5, #38); approval flow with audit trails (brief #63)

## Open questions

- **AgentCore Identity vs Entra Agent ID — the mapping focus is not in the corpus.** No entry names either product; "AgentCore Identity" never appears, and "Entra" only as a SAML IdP name (#272). Everything above is adjacent evidence (AgentCore policy #5/#38, WIF #363, CODA #248). To write the vendor comparison, fetch the two product doc roots first: https://docs.aws.amazon.com/bedrock/ and https://learn.microsoft.com/en-us/azure/ai-foundry/ — both **Open question** at corpus level.
- **What is the credential lifetime for an agent session?** CODA says "short-lived" and revocable (#248); #363 says "keyless"; neither gives a TTL, a rotation cadence, or a max session length for an autonomous agent. **Open question** — do not invent numbers.
- **How is per-agent identity expressed on the resource side?** The corpus shows the federated principal (#363) and the audit attribution (#248), but not the policy form that maps a given agent principal to a scoped role — IAM, an ABAC tag, or gateway config. **Open question.**
- **Is there a corpus-backed deprovisioning / identity-lifecycle mechanism for agents?** #8 names "lifecycle controls" and a registry as a pillar but does not describe deprovisioning. **Open question.**
- **Does the corpus support a "service principal + audit actor" pattern end-to-end?** The *audit actor* half is well-supported (#248 attribution, #63 approval audit trails); the *service principal* half is supported as concept (#54 non-human identities) but not as a named, documented construct in this window. Keep the Acme W30 increment scoped to "distinct principal + attributable log line."
- **Carry-over claims not in this window.** "Running LangGraph, Claude Agent SDK, and custom hooks with Agents CLI" (binds "Agent Identity principals") and "Cognito Identity SDK v10 for AI agents" — both cited in w29 — are **not** in the 2026-12-11 → 2026-12-25 window. Re-harvest or fetch the doc root before reusing.

## Decision summary

Give every agent its own non-human principal, authenticate it with short-lived federated (keyless) credentials, and make that principal the audit actor on every tool call — enforce identity outside the agent, not in its config. Prefer WIF/token exchange over static keys, scope credentials by duration as well as breadth, and make them revocable independent of the agent's lifecycle. Identity names the actor; policy (#5) and per-agent scopes (W29) decide the action. Treat per-agent identity as a governance program with a deprovision path, not a one-time provisioning step, and treat the IdP as a new availability dependency to monitor. Do not present per-agent identity as proof an action is safe, and publish no AgentCore Identity vs Entra Agent ID comparison until the corpus supports it.
