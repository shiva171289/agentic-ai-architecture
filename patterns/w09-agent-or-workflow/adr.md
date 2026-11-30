# ADR — Agent or workflow? (decision framework)

**Status:** accepted  
**Week:** w09

## Context

w08 separates plan from execution; not every ticket needs that flexibility.

Acme architects a decision matrix: refunds over $500 need workflow; lookups stay agentic.

Constraints for Acme Support:

- Latency: stay within the existing p95 budget for tier-1 replies unless the pattern adds explicit async paths.
- Cost: every extra model call or orchestration step must be attributable in traces.
- Evaluation: golden sets must name which step failed, not only final answer quality.
- Governance: writes stay behind approval gates; this week may add reads or planning artifacts only unless the calendar says otherwise.

## Decision

We adopt **Agent or workflow? (decision framework)** for this stage:

Document explicit criteria (tool count, branching, human approvals) before defaulting to agents.

Operational detail: Not every ticket needs an agent. Score the request and pick workflow or agent up front.

## Alternatives considered

| Option | Pros | Cons |
|--------|------|------|
| Agent for every ticket | One runtime to operate | Unpredictable cost on static checklists |
| Workflow only | Cheap and auditable | Cannot handle ambiguous customer phrasing |
| Plan-and-execute (w08) | Good for side effects | Overkill for read-only lookups |
| Decision matrix (this ADR) | Right shape per request class | Requires maintenance of criteria |

## When NOT to use

- A simpler published pattern (w01–w09) already meets the measured quality bar.
- Compliance requires a fully deterministic path with zero generative branching.
- Observability cannot attribute failures to a step in this pattern.
- The team has not defined rollback for agent for a job that is a static checklist.

## Consequences

### Positive

- Teachable increment on the Acme spine with pytest coverage.
- Cloud mapping focus: Decision criteria.
- Aligns with corpus guidance summarized in the brief.

### Negative / risks

- Agent for a job that is a static checklist — unpredictable cost.
- Additional surfaces to monitor compared with the prior week.
- Evaluation sets must expand to cover the new control shape.

## Failure modes

- **Primary:** Agent for a job that is a static checklist — unpredictable cost.
- **Silent quality drop:** mock tests pass but production traffic exposes a missing branch — mitigate with canary prompts in offline eval.
- **Runaway cost:** unbounded loops or fan-out — mitigate with caps in code, not prompts only.
- **Cross-boundary trust:** treat outputs from tools, workers, or MCP servers as untrusted input to the next step.

## Security notes

- Least-privilege credentials per tool, worker, and MCP server.
- No new write permissions without an approval workflow (w24+ for high impact).
- Log plan, tool args, and handoffs for audit; redact PII in shared stores.
- Review MCP and A2A endpoints in the same change window as IAM / RBAC updates.

## Cost / latency (order of magnitude)

- Mock mode: pennies per thousand runs on a laptop; use for pedagogy only.
- Managed cloud: dominated by model tokens plus orchestration overhead; measure per-step in staging.
- Agent or workflow? (decision framework) may add one or more serial steps versus the prior week — budget accordingly.

## Research grounding

- Anthropic — workflows have predefined code paths; agents direct their own process
- AWS prescriptive guidance on when to use Step Functions vs autonomous agents
- Microsoft Learn — choose deterministic workflow vs agentic extension

## Open questions

- Vendor feature names change frequently — verify AWS and Azure docs before production.
- No single canonical benchmark for this pattern on Acme-sized traffic — build a week-specific golden set.

## Decision summary

Document explicit criteria (tool count, branching, human approvals) before defaulting to agents. Measure Agent for a job that is a static checklist before widening permissions.
