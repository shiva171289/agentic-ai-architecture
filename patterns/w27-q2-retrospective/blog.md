---
title: "Q2 retrospective + design challenge: enterprise agentic architecture"
description: "Q2 retro reads Acme v2: what shipped, what broke in mock drills, and the fleet failure-mode catalogue before Q3 hardening."
pubDate: 2027-05-01
patternWeek: w27
level: Practitioner
acmeStage: w27
readMinutes: 14
---

# Q2 retrospective + design challenge: enterprise agentic architecture

## TLDR

- This week is a buffer: no new control-flow pattern, only a Q2 retrospective and a published design challenge.
- Acme v2 shipped key components: supervisor-worker handoff, a shared blackboard, sagas, a human-approval gate, and knowledge-graph retrieval.
- The main deliverable is a failure-mode catalogue and a design challenge for Q3 hardening.
- Fleet governance, observability, and cost control are now as critical as model quality.
- The design challenge asks teams to name one metric per agent, locate the handoff contract, and pick one failure mode to induce in a game day.

## What you will learn

- How to run a post-deployment retrospective for a multi-agent system.
- The top failure modes in a scaled agent fleet: seam drift, cost runaway, and shared-state poisoning.
- How to structure a design challenge that forces trade-off thinking.
- Why observability and fleet governance are prerequisites, not afterthoughts.
- How to use existing v2 patterns (handoff contracts, checkpoints, guardrails) to harden for Q3.

## Concepts

| Term | Plain explanation | Why it matters |
|------|-------------------|----------------|
| Fleet governance | Managing every agent in production from one view: registration, risk signals, quarantine | Without it you cannot attribute a failure to one box |
| Shadow agent | An unregistered agent that does agent-like work but evades governance | Unaccounted workloads widen the blast radius and reduce traceability |
| Seam failure | A breakdown at the handoff between agents, not inside one agent | Most fleet failures start when one agent misreads another's output |
| Handoff contract | A documented agreement between agents on input/output format and meaning | Prevents drift; must be versioned and testable |
| Checkpoint schema drift | A case resumes from saved state, but the expected data shape has moved | Causes silent failures in long-running cases |
| Cost runaway | A loop where agents keep calling each other, compounding token cost | Spend can grow without bound even when outputs look correct |
| Shared-state poisoning | One agent writes bad data to a shared store, corrupting every reader | Turns a single error into a fleet-wide incident |
| Guardrail boundary | Constraints enforced outside the agent's code, not inside it | Stops agents from bypassing safety rules between hops |
| Agent identity | A verifiable, unique identity for each agent, not per session | Enables attribution in a post-mortem |
| Workload identity | A verifiable identity issued to an agent, not to a user session | Makes each agent's actions attributable in audit logs |
| Model Context Protocol (MCP) | An open standard for a tool gateway that agents discover tools through | Keeps tool contracts outside agent code and governable in one place |

## Prerequisites

Builds on [w26 Multi-agent reference](/blog/w26-multi-agent-reference/). See the [story bible](https://github.com/shiva171289/agentic-ai-architecture/blob/main/projects/acme-support/docs/story-bible.md) for the cast and arc.

## Context

**Acme Manufacturing** sells Widget Pro and spare parts direct to consumers. Priya Sharma runs support; Marcus Chen owns the agent platform. Synthetic data lives in `data/policies.json` and `data/orders.json`.

Acme v2 launched in w26. It runs a supervisor, specialist workers, a shared blackboard for state, timer-driven background cases, refund/reship sagas, a human-approval gate, and knowledge-graph retrieval. The system passed its functional tests, then mock drills exposed coordination cost: retries that hid a bad handoff, a shared store that served stale state, and token spend that grew per step.

This week is not about shipping a new pattern. It is about stepping back. The goal is to retire the v2 doubts: catalogue the failure modes at scale and publish a design challenge for Q3 hardening.

The contrarian angle up front: more agents is not more resilience — it is more seams. The real question is not how many agents you can run, but which v2 flows could collapse back to one agent with no quality loss.

## Pattern

The pattern is a Q2 retrospective plus a design challenge. It is a buffer week: assess v2 and prepare for v3. The deliverable is not a new control-flow diagram but a failure-mode catalogue and a published challenge.

The design challenge: "Acme triples its agent fleet and its ticket volume in the same quarter. Design the failure-mode plan: which single metric per agent would have caught the first production regression, where the handoff contract lives, and the one failure mode you would induce on purpose in a game day before Q3."

The reference answer ties to the v2 patterns shipped this quarter: supervisor/worker handoff contracts (w15–w16), shared-state discipline on the blackboard (w18), durable checkpoints so a resumed case validates its schema (w19/w23), compensation for partial sagas (w22), the human gate on writes (w24), and per-step attribution for eval (w06/w26).

## Architecture

See `diagram.mmd` in this pattern folder and the rendered SVG on the lesson page.

**Logical walkthrough**

1. **Ingress** — a chat channel and `ticket.created` events enter through a gateway.
2. **Supervisor** — routes each request to a policy, logistics, or dispute specialist.
3. **Specialists** — do the domain work; each returns a result to the supervisor under the handoff contract.
4. **Shared blackboard and memory** — hold cross-agent state; the knowledge graph answers product–symptom–policy questions.
5. **Workflow** — runs the refund/reship saga with compensation and the human-approval gate for high-value writes.
6. **Tools/MCP** — specialists call tools through the Model Context Protocol (MCP) gateway.
7. **Observability and fleet registry** — record per-step traces, per-agent cost, and the fleet inventory the retrospective reads.

**Failure path:** a specialist writes stale data to the blackboard. A downstream agent reads it and returns a plausible but incorrect reply. The human gate misses the error because the mistake looks correct at the boundary. The failure lives in the handoff contract and the shared-state discipline — not in any single agent's logic.

The second contrarian angle: observability is the prerequisite, and most teams skipped it. Without per-step traces you cannot attribute a bad answer to a step, and every retry masks the failure it was meant to fix. If the w26 reference diagram shipped without per-box ownership and trace attribution, the honest Q2 finding is that it is aspirational, not operational.

## Scenario ladder

| Variant | When you need it | This week | Ships |
|---------|------------------|-----------|-------|
| Single-agent workflow | Simple, deterministic tasks where one augmented call is enough | No | w09 |
| **Q2 retrospective + design challenge** | Post-v2 assessment and Q3 planning for a multi-agent desk | **Yes** | w27 |
| Per-step eval at fleet scale | You must blame a box, not the final answer | No | w28+ |
| Fleet cost governance | Per-agent cost, SLOs, and burn-rate alerting | No | w34–w38 |
| Fleet identity and quarantine | Verifiable identity per agent; one-click quarantine of a rogue agent | No | w28+ |

## When not to use

Do not run multiple agents when a deterministic workflow (w09) would return the same answer cheaper and more testably. Avoid a multi-agent design if you lack per-step observability, versioned handoff contracts, or shared-state validation.

Treat "self-healing" and "agentic OS" as hype until you can point to the checkpoint, the compensation step, or the platform failover that did the recovering. The platform — not the agent — does the self-healing in every source this week.

## Try it

1. Add `projects/acme-support/core/quarter2_fleet.py`. It builds a fleet failure-mode catalogue from the v2 agents and names one metric per agent.
2. Read the catalogue. Check that every agent has an owner and a metric.
3. Publish the design challenge in `projects/acme-support/docs/challenges/q2-scale.md`.
4. Induce one failure in a mock game day. Start with seam drift.
5. Run the Acme tests:

```bash
cd projects/acme-support && uv run pytest
```

6. Run the pattern sample:

```bash
cd patterns/w27-q2-retrospective/code && uv run pytest
```

Follow [STAGES.md](https://github.com/shiva171289/agentic-ai-architecture/blob/main/projects/acme-support/STAGES.md) and `git checkout stage-w27` after tags publish.

## Architect's notebook

| Field | Notes |
|-------|--------|
| Decision | Freeze v2 and publish a fleet failure-mode catalogue plus a design challenge instead of shipping new code |
| Rejected alternative | Building a self-healing agent; deemed premature without per-step observability |
| Top failure mode | Seam drift — a misread handoff between agents, made worse by unversioned contracts |
| Cost hint | Order of $5–25 per 1k runs on managed cloud; a retrospective adds no serial step, but cost runaway hides inside a loop |
| NFRs | Traceability, auditability, cost control, and resilience to one induced failure |

## Reference implementation

- Pattern sample: `patterns/w27-q2-retrospective/code` — cloud-agnostic core, AWS and Azure adapter stubs, a mock LLM, and pytest tests that run without API keys.
- Acme increment: `projects/acme-support/core/quarter2_fleet.py` and `projects/acme-support/docs/challenges/q2-scale.md`.
- ADR: `patterns/w27-q2-retrospective/adr.md`.

## AWS

Use Amazon Bedrock for models and AgentCore Runtime for the agents. AgentCore Gateway exposes MCP tools; DynamoDB holds shared state; Step Functions runs the deterministic saga segments and the human-approval task; EventBridge carries ticket events. For the fleet view this week is about, AWS Agent Registry provides one-click quarantine and shadow-agent detection, and CloudWatch Omni with X-Ray carries per-agent cost and traces. **Verify current service names in AWS documentation.**

## Azure

Use Microsoft Foundry for models and the Foundry Agent Service for the agents. APIM fronts the endpoints; Foundry Toolbox groups tools behind one MCP-style endpoint; Cosmos DB holds shared state; Durable Functions runs the saga and the approval activity; Event Grid carries events; Application Insights is the observability spine. Azure assembles fleet quarantine from agent resources plus Azure Policy rather than one console. **Verify current service names in Microsoft Learn.**

## Production checklist

See the [Production Readiness Checklist](/production-readiness-checklist/).

- [ ] Every agent is registered in the fleet console with an owner and a metric.
- [ ] Handoff contracts are versioned and testable.
- [ ] Per-step traces are enabled and attributable.
- [ ] Cost monitoring covers per-agent and per-session burn rates.
- [ ] Shared-state writes are validated and idempotent.
- [ ] Guardrails are enforced at the boundary, not in agent code.
- [ ] Each agent has a verifiable workload identity, not a shared session identity.
- [ ] One failure mode has been induced and contained in a game day.

## Next week

Continue to [w28 Prompt injection defense](/blog/w28-prompt-injection-defense/).

## Further reading

- AWS — "Deflection is dead, the handoff is next" (Contact Resolutions flow).
- AWS — Agent Tokenomics Framework and AgentCore per-agent cost visibility.
- Google Cloud — reliability from proactive capacity planning and network reroute.
- Telia — fewer than half of enterprise AI pilots reach production; the wins are team-owned agents behind shared orchestration, identity at every hop, and a human on every write.

## Disclaimer

Views and examples are my own, for learning purposes, and do not represent my employer.
