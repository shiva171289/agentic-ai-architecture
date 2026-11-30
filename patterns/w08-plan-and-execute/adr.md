# ADR — Plan-and-execute

**Status:** accepted  
**Week:** w08

## Context

w07 ReAct lets the model choose tools at runtime; side-effect flows need an approved plan first.

Acme plans a replacement-parts flow: verify warranty → check inventory → create shipment.

Constraints for Acme Support:

- Latency: stay within the existing p95 budget for tier-1 replies unless the pattern adds explicit async paths.
- Cost: every extra model call or orchestration step must be attributable in traces.
- Evaluation: golden sets must name which step failed, not only final answer quality.
- Governance: writes stay behind approval gates; this week may add reads or planning artifacts only unless the calendar says otherwise.

## Decision

We adopt **Plan-and-execute** for this stage:

Separate plan generation from execution so humans can approve plans before side effects.

Operational detail: The planner writes an ordered checklist once; the executor runs each step with fixed tools.

## Alternatives considered

| Option | Pros | Cons |
|--------|------|------|
| Single augmented call (w01) | Lowest latency and cost | Cannot express this control shape |
| Fixed workflow only | Deterministic and auditable | Cannot handle open-ended branch points |
| Full multi-agent fleet (w26) | Covers complex domains | Premature before measuring simpler path |
| This week's pattern | Matches Acme stage need | More moving parts to operate and eval |

## When NOT to use

- A simpler published pattern (w01–w08) already meets the measured quality bar.
- Compliance requires a fully deterministic path with zero generative branching.
- Observability cannot attribute failures to a step in this pattern.
- The team has not defined rollback for plan drift.

## Consequences

### Positive

- Teachable increment on the Acme spine with pytest coverage.
- Cloud mapping focus: Long-running planners.
- Aligns with corpus guidance summarized in the brief.

### Negative / risks

- Plan drift — the executor invents steps not in the approved plan.
- Additional surfaces to monitor compared with the prior week.
- Evaluation sets must expand to cover the new control shape.

## Failure modes

- **Primary:** Plan drift — the executor invents steps not in the approved plan.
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
- Plan-and-execute may add one or more serial steps versus the prior week — budget accordingly.

## Research grounding

- Anthropic Building effective agents — plan in code where steps are fixed
- LangGraph plan-and-execute tutorials — verify current docs
- LLMCompiler / plan-and-execute survey papers — plan drift mitigation

## Open questions

- Vendor feature names change frequently — verify AWS and Azure docs before production.
- No single canonical benchmark for this pattern on Acme-sized traffic — build a week-specific golden set.

## Decision summary

Separate plan generation from execution so humans can approve plans before side effects. Measure Plan drift before widening permissions.
