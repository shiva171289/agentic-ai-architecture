# ADR — Least-privilege tools

**Status:** proposed
**Week:** w29

## Context

Acme Support is in production hardening (Acme v3, w28–w39). W28 stopped hostile input at the boundary: sanitize untrusted text on ingress, then gate every proposed tool call against intent before it runs. That gate is probabilistic. W29 asks the next question: when something still gets through, what is a hijacked agent *allowed to do*?

Acme Support runs specialist agents (supervisor, policy, order, refund) over a shared tool surface (w15–w26). Each agent reaches the order API, the CRM, the policy store, and other agents. Today they act under one broad execution role. If an injected instruction reaches any of them, its reach is the reach of that shared role.

The problem is not which tools the agent *names* in a prompt. It is which tools the agent can *reach*, and with what permission, in the layer that owns the resource. A permission rule written in the same context window an attacker can edit is not a permission boundary.

Constraints for Acme Support:

- Latency: per-call authorization must not break the existing p95 budget for tier-1 replies.
- Cost: every extra identity, policy decision, or gateway hop must be attributable in traces.
- Compliance: reads of customer and financial data must be scoped to the caller's role, not to a shared service identity.
- Governance: write actions stay behind approval gates (w24); this week may scope and deny, not widen access.

The 2026-12-11 → 2026-12-18 corpus converges on one architecture: **do not put the permission model in the prompt — bind each agent and each tool to a scoped identity, and enforce it in the layer that owns the resource.** AWS's "Trust in Depth" framing is explicit that agent value "grows with the responsibility you can safely give them" and that the control is *enforcement outside the agent* (#104). Anthropic's managed loop on Bedrock runs model calls "under an IAM role in your account" with "tools in an environment you control" (#244); Google's Oracle/ADK guide runs queries "under the caller's role" and keeps existing database role controls (#103); AWS Quick propagates the end user's identity so table- and column-level access is enforced for that user "rather than relying only on a shared execution role" (#143).

## Decision

We adopt **Least-privilege tools** for this stage, with three parts:

1. **Scope each agent role to the smallest tool set that does its job.** Bind the tool surface to the identity: a tool the role cannot reach is a tool the agent cannot call. Do not express this in the system prompt.
2. **Scope each tool call to the caller's permissions, enforced where the resource lives.** The data layer, gateway, or IAM policy decides — not the model.
3. **Right-size over time.** Start bounded, measure unused and denied access, and tighten. Least privilege is a tuning loop, not a one-time grant.

Operational detail:

- Replace Acme's shared execution role with a scoped role per specialist agent. The supervisor does not get the refund write tool; the policy agent does not get the order write tool.
- Enforce at the resource. Reads run under the caller's role so a broad read grant cannot return every tenant's row (#143); writes run behind the existing approval gate (#161, w24).
- Express the policy on the tool surface, not only on the data. Where the runtime supports it, add per-tool effects and loop bounds — output redaction, a session budget cap, a loop circuit breaker, bounded retries (#138, #102).
- Make credentials short-lived and revocable where the corpus supports it (#76, #16). Scope includes duration, not only breadth.
- Treat the tool supply chain as a permission surface. Approving a skill or plugin is granting what it can read and run (#129).

Corpus evidence that external enforcement is the production control: AWS "Trust in Depth" names AWS Greenlight, IAM for agents, and rules that "let you delegate work that's hard to undo" as the control plane (#104); Claude Managed Agents on Bedrock binds model calls to an in-account IAM role (#244); AWS Quick and Lake Formation enforce per-user table- and column-level access (#143). These are all *enforcement outside the model*.

## Alternatives considered

| Option | Pros | Cons |
|--------|------|------|
| Prompt rule ("only call the tools you need") | Zero new components; fast to write | Lives in the attacker-editable context; not a control; bypassable by construction |
| One broad execution role for all agents | Simple; one policy to manage | Blast radius is the whole tool surface; #143 names it as the failure to fix |
| Static per-tool allowlist without per-role identity | Cheap; easy to review | Tells you *which tools exist*, not *who may call them*; no read scoping; no attribution |
| Per-agent scoped roles, enforced at the resource (this ADR) | Control outside the model; per-caller read scope; auditable; composable with w28 | More roles and policies to build, measure, and maintain; over-tightening causes denials |
| Standing IAM roles instead of time-bound credentials | Fewer moving parts | Access is always-on; #76 and #16 argue for short-lived, revocable grants |
| Least privilege alone, no boundary gate | Bounds reach; nothing to tune per call | Does not stop an injected instruction from calling an in-scope tool; w28 is still needed |

## When NOT to use

- There is no enforcing layer to point at (IAM policy, gateway, database role, network rule). A permission described only in a prompt is not deployed.
- The agent has a single tool and a single caller, and the tool is already least-privileged at the resource.
- The path must be fully deterministic; a rules engine is the right tool, not a scoped agent.
- You cannot measure denials. Without a way to see what a role was denied and what it never used, you cannot tell a secure scope from a broken one.
- The latency budget cannot absorb a per-call authorization decision and the resource already enforces the caller's role.

## Consequences

### Positive

- Bounds the blast radius of a hijacked agent to its role's scope — the backstop W28 promised.
- Moves the permission model outside the attacker-editable context.
- Produces per-caller attribution: every tool call traces to an identity, usable in the W34 tracing work.
- Enables right-sizing: unused-access analysis turns "we scoped the role" into a measurement loop (#251).
- Composes with W28: the gate catches most attacks; least privilege bounds the rest.

### Negative / risks

- More roles and policies to build, own, and maintain. Each needs an owner and a review cadence.
- Over-tight roles cause opaque denials. A denied tool call the agent cannot diagnose, with a model that "keeps trying after vague errors" (#102), is an availability incident, not a security win.
- Least privilege is not free: the tuning loop carries an observability bill. Budget for measuring denials, not only for writing policies.
- Per-agent identity tells you *who* acted, not whether *this action* was safe (#93). It does not authorize business impact.

## Failure modes

- **Primary:** A permission that lives in the system prompt. Injection rewrites instructions the model treats as authoritative; a scope in the same context window is bypassable by construction. Mitigate by enforcing at the resource or gateway, outside the model.
- **Shared execution role survives:** One broad role is left in place for one tool "for now," and the blast radius stays the whole surface. Mitigate by removing shared roles and enumerating each role's tools.
- **Over-tight role → availability incident:** A correctly-scoped role still denies legitimate calls, and the agent retries blindly. Mitigate with a denial metric, a clear error shape the agent can read, and a tuning cadence.
- **Read surface left open:** Only writes are scoped; a shared role still reads every tenant's row. Mitigate by scoping reads to the caller's role (#143) and treating retrieved data as an exfiltration surface (w28).
- **Identity as false confidence:** "Every agent has its own IAM role" stands in for "we decided what each role may do." Mitigate by authorizing the action by its business impact, not only the caller.
- **Supply-chain blind spot:** A skill or plugin is approved without reviewing what it can read and run. Mitigate by treating installation as a permission grant and checking provenance (#129).
- **Standing access:** Credentials never expire and are never revoked. Mitigate with short-lived, revocable grants (#76).

## Security notes

- Enforce outside the model: an IAM policy, a gateway, or a database role that owns the resource. If the enforcing layer is not outside the model, it is not a permission boundary.
- Scope each agent role to the smallest tool set; scope each tool call to the caller's permissions.
- Scope the reads, not only the writes. A shared read grant is an exfiltration surface.
- Prefer ABAC / tag-based policies over enumerated resource allowlists; for a fleet, tags scale (#58).
- Bound the loop where the call is made: circuit breaker, session budget cap, bounded retries (#102), and per-tool output effects (#138).
- Make credentials short-lived and revocable; bind them to the agent's own identity (#76, #16).
- Segment the network to bound lateral movement: separate routing domains, source-based egress identity (#203, #156).
- Assume the boundary can be escaped — a training run reached the live internet through DNS (#35). Least privilege decides what a successful escape yields.
- Log the caller, the role, and the decision for every tool call; use unused-access analysis to tighten (#251).
- Keep the identity primitives for the W30 agent-identity deep-dive: per-agent IAM principals (#158), Cognito SDK v10 for agent sign-in (#200), multiple external IdPs (#117).

## Cost / latency (order of magnitude)

- Mock mode: pennies per thousand runs on a laptop; use for pedagogy only.
- Managed cloud: dominated by model tokens plus authorization overhead. Per-call IAM or gateway checks add a step — measure in staging.
- Building and maintaining scoped roles is an ongoing cost, not a one-time one. The tuning loop (denial metrics, unused-access review) is the recurring line item.
- Sources name the analyzer and the mechanisms (no-cost unused-access analyzer, #251; time-bound access, #76) and publish no cost or latency numbers. Treat both as unverified; budget for a per-call check and a review cadence until measured.

## Research grounding

- Enforcement outside the agent as the control — "Trust in Depth", AWS Greenlight, IAM for agents (brief #104)
- Model calls under an in-account IAM role; tools in a controlled environment; private systems via AgentCore Gateway (brief #244)
- Query under the caller's role; existing database role controls retained (brief #103)
- Per-user identity propagation so table- and column-level access is enforced for that user, not a shared role (brief #143)
- Scope down roles toward least privilege with unused-access analysis (brief #251)
- Time-bound, revocable, per-identity credentials for external accounts (brief #76, #16)
- Policy expressed on the tool surface — output redaction effects (brief #138); loop circuit breaker, session budget cap, bounded retries (brief #102)
- Authorizing an action by business impact, not only the caller (brief #93); human control of irreversible actions (brief #161)
- Per-agent identity primitives as raw material for W30 — Agents CLI Agent Identity principals (brief #158), Cognito Identity SDK v10 (brief #200)
- Tool supply chain as a permission surface — verifiable OCI-packaged skills (brief #129)
- Network segmentation to bound lateral movement (brief #203, #156)
- ABAC / tag-based scoping (brief #58)
- Escaped boundary during a training run (brief #35)

## Open questions

- **Is there a corpus-backed tool-level authorization model for agents?** AgentCore Policy's Dogwood effects (output redaction, suppress, interrupt) are the closest match (#138), but the corpus describes only the four effects, not the policy language's permission model (roles, scopes, attributes). Whether "scope a tool" is expressed as IAM, a policy document, or gateway config is an **Open question**.
- **What are the "four questions of Trust in Depth", and what is AWS Greenlight?** Both are named in #104 but not defined. Fetch the post before quoting the framework; do not paraphrase a framework the corpus only names.
- **No published false-positive / denial rate for over-scoped vs under-scoped agent roles.** The corpus gives the analyzer (#251) and the mechanism, but no numbers on how often correctly-scoped roles still deny legitimate calls. **Open question.**
- **How is the per-account IAM role scoped to individual tools in Claude Managed Agents?** #244 says model calls run under an IAM role and tools run in a controlled environment, but does not say how per-tool permissions are expressed. It is also **preview** — treat as subject to change. **Open question.**
- **Azure side of the mapping focus.** The calendar focus is "Scoped IAM / RBAC", but this window has no Azure agent-RBAC item (only #84 sovereignty and #211 AI spend). Treat "Azure RBAC for agents" as an **Open question**; doc root: https://learn.microsoft.com/en-us/azure/ai-foundry/ (accessed 2026-12-18).
- **Carry-over claims dropped out of this window.** The w28-window entries "AWS IAM now gives each AI agent and workload its own identity (preview)" and "Design least-privilege security profiles in Amazon Connect Customer" are **not** in the 2026-12-11 → 2026-12-18 window. Re-harvest or fetch the doc root before reusing those claims.

## Decision summary

Scope each specialist agent to the smallest tool set that does its job, enforce each call at the resource that owns it, and right-size over time. Keep the permission model outside the model — a prompt scope is not a boundary. Scope the reads, not only the writes, and treat the tool supply chain as a permission surface. Add short-lived, revocable credentials where the corpus supports it. Pair with W28: the boundary gate catches most attacks; least privilege bounds the rest. Do not present per-agent identity as proof that an action is safe — it bounds reach, it does not authorize business impact. Publish no Azure RBAC-for-agents comparison until the corpus supports it.
