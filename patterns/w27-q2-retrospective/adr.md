# ADR — Q2 retrospective + design challenge

**Status:** proposed
**Week:** w27

## Context

w15–w26 complete Acme v2. The multi-agent support desk now runs a supervisor, specialist agents, a shared blackboard, timer-driven background cases, refund/reship sagas, a human-approval gate, and knowledge-graph RAG. Q2 closes here.

This is a buffer week. The deliverable is not a new control-flow pattern. It is the retrospective artefact and a published design challenge: *"Acme now runs 3× the agents at 3× the ticket volume; what breaks first, and how would you see it break?"*

The corpus this month aligns with that question. The newest cloud releases govern, observe, and cost a **fleet** of agents rather than add another one. AWS Agent Registry gained a fleet view with one-click quarantine and shadow-agent detection. AgentCore Observability added per-agent cost visibility. Google Cloud published an AgentOps/CICD blueprint for multi-agent discovery. AWS published an "agentic OS" that coordinates isolated workers over an append-only event log. Read the corpus as a list of failure modes that vendors have already met in production.

Constraints for Acme Support:

- Latency: stay within the existing p95 budget for tier-1 replies unless the pattern adds explicit async paths.
- Cost: every extra model call or orchestration step must be attributable in traces.
- Evaluation: golden sets must name which step failed, not only final answer quality.
- Governance: writes stay behind approval gates; this week may add reads or planning artifacts only unless the calendar says otherwise.

## Decision

We adopt **Q2 retrospective + design challenge** for this stage:

Close Q2 with a failure-mode catalogue for the v2 fleet, then publish the design challenge before Q3 production-hardening begins.

Operational detail: the retrospective inspects Acme v2 over the quarter — what shipped, what broke in mock drills, and how the desk behaves at 3× agents and 3× ticket volume. The primary failure class at scale is the **seam**, not the model: a specialist returns a plausible-but-wrong result, the shared blackboard holds stale state, or a resumed case validates its checkpoint against a schema that moved.

The reference answer to the design challenge ties to the v2 patterns shipped this quarter: supervisor/worker handoff contracts (w15–w16), shared-state discipline on the blackboard (w18), durable checkpoints so a resumed case validates its schema (w19/w23), compensation for partial sagas (w22), the human gate on writes (w24), and per-step attribution for eval (w06/w26).

## Alternatives considered

| Option | Pros | Cons |
|--------|------|------|
| Skip the retrospective | Saves a buffer week | Q3 priorities become guesswork; failure modes stay unowned |
| Add a new control-flow pattern | Visible shipped increment | Buffer-week scope creep; the seams are already the weak point |
| Catalog failure modes + challenge (this ADR) | Informs the Q3 backlog; assigns a metric and an owner per failure | Facilitator time; the challenge needs curation |

## When NOT to use

- A simpler published pattern (w01–w26) already meets the measured quality bar.
- Compliance requires a fully deterministic path with zero generative branching.
- Observability cannot attribute failures to a step in this pattern — then the retrospective cannot blame a box and must fix tracing first.
- The team has not defined rollback for a fleet change made from the retrospective.

## Consequences

### Positive

- Slows coordination cost before Q3 production hardening.
- Gives Q3 a per-agent metric, a handoff contract owner, and one induced failure per quarter.
- Aligns with corpus guidance summarized in the brief.

### Negative / risks

- The catalogue becomes aspirational if W26 shipped a reference diagram without per-box ownership and trace attribution.
- Additional surfaces to monitor compared with the prior week.
- Evaluation sets must expand to cover the fleet, not the single path.

## Failure modes

- **Primary:** Unowned agents at scale — if you cannot list the fleet, you cannot attribute a failure to one box.
- **Seam drift:** a specialist returns a plausible-but-wrong result, or a resumed case validates a checkpoint against a moved schema — mitigate with typed handoff contracts and schema-versioned checkpoints.
- **Cost runaway:** cost compounds per step, so a runaway loop is a runaway bill that a quality-only retrospective misses — mitigate with per-agent cost caps in code, not prompts.
- **Shared-state poisoning:** cross-agent memory and knowledge graphs let one bad write become a fleet-wide blast radius — mitigate with write gates and lineage.
- **Guardrail bypass between hops:** per-agent guardrails are the multi-agent anti-pattern — enforce at the boundary, outside the agent's code.
- **Silent quality drop:** mock tests pass but production traffic exposes a missing branch — mitigate with canary prompts in offline eval.

## Security notes

- Identity per agent, not per session — each agent's action must be attributable (e.g. in CloudTrail) before any post-mortem is useful.
- Least-privilege credentials per tool, worker, and MCP server.
- No new write permissions without an approval workflow (w24+ for high impact).
- Log plan, tool args, and handoffs for audit; redact PII in shared stores.
- Review MCP and A2A endpoints in the same change window as IAM / RBAC updates.

## Cost / latency (order of magnitude)

- Mock mode: pennies per thousand runs on a laptop; use for pedagogy only.
- Managed cloud: dominated by model tokens plus orchestration overhead; measure per-agent cost in staging, not only per request.
- A retrospective week adds facilitator effort, not runtime steps; the design challenge adds no serial step versus the prior week.

## Research grounding

- Fleet governance — registry, quarantine, and shadow-agent detection (AWS Agent Registry)
- Per-agent cost and SLO signals — AgentCore cost visibility, CloudWatch Omni
- Failure-pattern encoding and induced failures — AWS DevOps Agent skills
- NIST AI RMF for multi-agent ownership (referenced by name; out of `allowed_link_hosts`)

## Open questions

- **Where is the Acme handoff contract written down?** The corpus recommends typed inter-agent messages (w20) and shared memory, but names no canonical schema for "what a specialist returns to its supervisor".
- **What does a multi-agent golden set look like?** Eval must blame a box; no source gives a sample size, a sampling rate, or a pass threshold for a variable-shape multi-agent path.
- **Which failure mode do you induce first?** The AWS DevOps Agent post validates skills with induced failures but publishes no catalogue.
- **Do per-agent cost/SLO signals catch quality regressions, or only spend?** No source ties a cost spike to a correctness drop.
- Vendor feature names change frequently — verify AWS and Azure docs before production.

## Decision summary

Close Q2 with a fleet failure-mode catalogue and publish the design challenge before Q3 hardening. Measure the unowned-agent and seam failure modes first, with per-agent identity and a metric per agent, before widening permissions.
