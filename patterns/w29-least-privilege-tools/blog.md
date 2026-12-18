---
title: "Least-privilege tools: scope the agent, not the prompt"
description: "Least-privilege tools: scope each agent role to the smallest tool set and enforce each call at the resource that owns it — outside the model."
pubDate: 2026-12-18
patternWeek: w29
level: Production
acmeStage: w29
readMinutes: 10
---

# Least-privilege tools: scope the agent, not the prompt

Last week we stopped hostile input at the boundary: sanitize untrusted content at ingress, then gate every proposed tool call against intent at egress. That gate is probabilistic. It catches most attacks. This week assumes some of them still get through — and asks a narrower question. When an agent is hijacked, what is it *allowed to do*?

## TLDR

- Scope each agent role to the smallest tool set it needs. Bind tools to identity, not to a prompt.
- Enforce each tool call in the layer that owns the resource — an IAM (Identity and Access Management) policy, a gateway, or a database role — not in the model.
- A permission rule written in the prompt is not a boundary. The attacker can edit the same context window.
- Scope the reads, not only the writes. A shared read grant is an exfiltration surface.
- Right-size over time: measure denied and unused access, then tighten. Least privilege is a tuning loop, not a one-time grant.

## What you will learn

- How to split a shared agent fleet into per-role scoped identities with a minimal tool surface.
- Where to enforce access, and why "outside the model" is the whole point.
- How to scope reads so one tenant's data is not visible to another tenant's agent.
- How to detect over-provisioned (unused) and under-provisioned (denied) access using cloud-native tooling.
- Why per-agent identity tells you *who* acted, but not whether *this action* was safe.

## Concepts

| Term | Plain explanation | Why it matters |
|------|-------------------|----------------|
| Least privilege | Grant only the access a job needs, nothing more. | Shrinks the damage if an agent is compromised. |
| Scoped identity / role | A distinct identity (for example, an IAM role) tied to one agent function. | Enables per-agent control and an audit trail per caller. |
| Policy decision point (PDP) | The component that decides whether a proposed call is allowed. | Must sit outside the agent, so the agent cannot rewrite it. |
| Resource-layer enforcement | The access check happens where the data or service lives — a database role, a gateway, a network rule. | Closes the bypass where the model merely *claims* a permission. |
| IAM (Identity and Access Management) | A policy system that binds an identity to the resources it may use. | The role's scope is written and enforced here, outside the model. |
| API (application programming interface) | The callable interface a tool exposes to a program. | Each tool call crosses an API — the point where scope is enforced. |
| ABAC (Attribute-Based Access Control) | Access depends on attributes such as role tags or resource tags, not an enumerated list. | Scales to a fleet; tags beat per-resource allowlists. |
| Blast radius | How far the damage spreads if a component is compromised. | Least-privilege tools bound the blast radius of a hijacked agent. |
| Unused-access analysis | Tooling that reports permissions a role holds but never uses. | Turns "we scoped the role" into a measurement you can act on. |
| Short-lived credentials | Credentials that expire quickly and can be revoked. | Scope includes duration, not only breadth. |
| Read scope | The row or column predicate the resource applies to a caller's reads. | Stops a broad read grant from returning every tenant's row. |

## Prerequisites

- **w28 — Prompt injection defense:** the boundary gate this week builds on. Least privilege is the backstop it promised, not a replacement.
- **w24 — Human-in-the-loop:** writes still pass an approval gate for high-value actions.
- **w15 — Supervisor pattern:** the routing layer whose specialists now each get their own role.
- **w10 — Tool calling:** the typed tool surface that scope is applied to.

## Context

Acme Manufacturing runs a support automation system with specialist agents: a supervisor, and policy, order, and refund agents, all over one shared tool surface — the order API (application programming interface), the CRM (customer relationship management system), the policy store, and messages between agents. Until this week, every one of them acted under a single broad execution role.

That is the problem in one sentence. If an injected instruction reaches any specialist, its reach is the reach of that shared role. The question is not which tools the agent *names* in a prompt. It is which tools the agent can *reach*, and with what permission, in the layer that owns the resource.

Four constraints shape the decision:

- **Latency.** A per-call authorization check must fit the existing p95 (95th-percentile) latency budget for tier-1 replies.
- **Cost.** Every extra identity, decision, or gateway hop must be attributable in traces.
- **Compliance.** Reads of customer and financial data must be scoped to the caller's role, not to a shared service identity.
- **Governance.** Write actions stay behind the w24 approval gate. This week may scope and deny access — it may not widen it.

## Pattern

Think of a hospital. A nurse does not get surgical tools. A pharmacist does not read X-rays. Nobody hands out master keys and asks staff to "please only open the doors you need." Access is scoped to the role, and it is enforced at the door hardware — not in a policy memo.

Least-privilege tools has three parts:

1. **Scope each agent role to the smallest tool set that does its job.** Bind the tool surface to the identity: a tool the role cannot reach is a tool the agent cannot call. Do not express this in the system prompt.
2. **Scope each tool call to the caller's permissions, enforced where the resource lives.** The data layer, gateway, or IAM policy decides — not the model.
3. **Right-size over time.** Start bounded, measure unused and denied access, and tighten. A role that is too small fails as surely as one that is too big; it just fails differently.

The operational form of that: replace the shared execution role with a scoped role per specialist. The supervisor does not get the refund write tool; the policy agent does not get the order write tool. Reads run under the caller's role. Writes stay behind the approval gate. And the loop is bounded where the call is made — a session budget cap, a circuit breaker, bounded retries, and per-tool output effects such as redaction.

## Architecture

The diagram in `diagram.mmd` walks the flow. A supervisor receives a request and routes it to a specialist. Each specialist runs under its own scoped identity and reaches only its slice of the tool surface. When it proposes a call, the call hits the enforcement layer — a policy decision point, a gateway, or a database role — *before* it reaches the resource.

The resource layer owns the data, so it also owns the read scope: the orders database, the CRM, and the policy store apply the caller's role predicate, not a shared grant. Every decision is written to an audit log with the caller, the role, and the verdict.

The telling arrow is the dashed one. A hijacked refund agent proposes `update_order`. It never reaches the resource: the enforcement layer denies it, and the denial is logged. The model never held the permission, so there is nothing for the injection to rewrite.

## Scenario ladder

The full family of variants. Only this week's row is implemented now.

| Variant | When you need it | This week | Ships |
|---------|------------------|-----------|-------|
| System-prompt permission rule | Never for security — a scope in the attacker-editable context is bypassable by construction | No | anti-pattern |
| Static per-tool allowlist (no per-role identity) | You only need to know which tools exist, not who may call them | No | superseded |
| **Per-agent scoped roles, enforced at the resource** | Agents are hijackable and an enforcing layer exists (IAM policy, gateway, database role) | **Yes** | w29 |
| Agent identity | Per-agent verifiable identity and audit actor | No | w30 |
| MCP gateway | A central tool gateway and policy enforcement | No | w31 |
| Offline evals | A golden set for role scopes and denials | No | w32 |
| Online evals | Production regression sampling and denial metrics | No | w33 |
| OpenTelemetry (OTel) tracing | Trace supervisor → tools, including the authorization verdict | No | w34 |
| Reliability and fallbacks | Circuit breaker and degraded mode when the decision point is unavailable | No | w36 |

## When not to use

- **There is no enforcing layer to point at.** No IAM policy, gateway, database role, or network rule means a permission described only in a prompt — which is not deployed.
- **One tool, one caller, already least-privileged at the resource.** Scoping adds roles without adding a control.
- **The path must be fully deterministic.** A rules engine is the right tool, not a scoped agent.
- **You cannot measure denials.** Without visibility into what a role never used and what it was denied, you cannot tell a secure scope from a broken one.
- **The latency budget cannot absorb a per-call decision** and the resource already enforces the caller's role.

## Try it

The Acme increment this week adds role-scoped tool enforcement to the running sample.

1. Open `projects/acme-support/core/permissions.py`.
2. Read `ROLE_TOOLS`: each specialist role is bound to the smallest tool set that does its job.
3. Run the suite from `projects/acme-support/`:

```bash
uv run pytest tests/test_permissions.py
```

4. Note the tests that prove the boundary: a refund agent cannot reach `update_order`; the same tool is in scope for the order agent and out of scope for the policy agent.
5. Run the whole suite to confirm the increment did not break earlier stages:

```bash
uv run pytest
```

The stage is tagged `stage-w29` and logged in `projects/acme-support/STAGES.md`. Everything runs in mock mode — no API keys.

## Architect's notebook

| Field | Notes |
|-------|-------|
| Decision | Per-agent scoped roles, each enforced at the resource that owns the tool |
| Rejected alternative | A prompt-scoped permission, or one shared execution role for all specialists |
| Top failure mode | An over-tight role denies a legitimate call and the agent retries blindly — an availability incident, not a security win |
| Cost hint | Mock mode is near-zero; managed cloud is dominated by model tokens plus a per-call authorization step (order of magnitude) |
| NFRs | Latency (per-call auth inside the p95 budget), security (blast radius), audit (per-caller attribution), availability (denials measured and tuned) |

## Reference implementation

- Pattern sample: `patterns/w29-least-privilege-tools/code/README.md` — a mock policy decision point, role-to-tool binding, read scope, and a right-sizing report.
- Acme spine: `projects/acme-support/core/permissions.py` — the role-scoped tool surface for the specialists.

## AWS

- **Per-agent identity:** one IAM role per specialist, replacing the shared execution role.
- **Decision point:** Bedrock AgentCore Gateway and AgentCore Policy authorize the proposed call before it executes.
- **Resource-layer access:** Amazon Lake Formation applies per-user table- and column-level access, so reads run under the caller's role.
- **Short-lived credentials:** IAM Cross Organization Delegation issues time-bound, revocable grants recorded in CloudTrail.
- **Right-sizing:** the no-cost IAM unused-access analyzer reports permissions to remove.
- **Loop bounds and effects:** a session budget cap, bounded retries, and per-tool output effects such as redaction.
- **Audit:** CloudWatch Logs and CloudTrail record the caller, the role, and the decision per call.

## Azure

- **Per-agent identity:** a Microsoft Entra managed identity per agent, with scoped Azure RBAC role assignments.
- **Decision point:** APIM policy and Azure Policy authorize the call at the boundary.
- **Resource-layer access:** Azure RBAC scopes resource access; Microsoft Purview can extend column-level control.
- **Short-lived credentials:** Azure Key Vault plus the Entra token service.
- **Audit:** Application Insights and Entra sign-in logs.
- **Open question:** Azure RBAC *for agents* — a corpus-backed pattern for scoping an agent's tool surface — has no source this window. Treat the Azure column as an assembly and verify in Microsoft Learn.

## Production checklist

- [ ] Each agent runs under its own identity, not a shared execution role.
- [ ] The tool surface is bound to the identity, not written in a prompt.
- [ ] Every call is authorized in a layer outside the model.
- [ ] Reads are scoped to the caller's role, not only writes.
- [ ] Every call logs the caller, the role, and the decision.
- [ ] Credentials are short-lived and revocable.
- [ ] Loop bounds are set: budget cap, circuit breaker, bounded retries.
- [ ] Unused and denied access are measured on a review cadence.

## Next week

**w30 — Agent identity:** where these per-agent principals come from, how they federate across systems, and how the audit actor is established.

## Further reading

- AWS: "Trust in Depth at work" — enforcement outside the agent.
- AWS: Claude Managed Agents for Amazon Bedrock — model calls under an in-account IAM role (preview).
- AWS: IAM no-cost unused-access analyzer — scope roles down toward least privilege.
- AWS: Quick trusted identity propagation — Lake Formation per-user access.
- Google Cloud: connecting agents to Oracle with ADK, MCP, and A2UI — queries under the caller's role.
- AWS: new effects with Bedrock Guardrails in AgentCore Policy authoring.
- Google Cloud: which ADK runtime control to choose — circuit breaker, budget cap, bounded retries.
- NVIDIA: making agentic artifact distribution more secure with verifiable, OCI-packaged skills.

## Disclaimer

Views and examples are my own, for learning purposes, and do not represent my employer.
