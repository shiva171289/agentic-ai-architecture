# ADR — Q1 retrospective + design challenge

**Status:** accepted  
**Week:** w14

## Context

w01–w13 complete Acme v1; measure before multi-agent expansion.

Acme simulates 10× return volume and documents bottlenecks for v2.

Constraints for Acme Support:

- Latency: stay within the existing p95 budget for tier-1 replies unless the pattern adds explicit async paths.
- Cost: every extra model call or orchestration step must be attributable in traces.
- Evaluation: golden sets must name which step failed, not only final answer quality.
- Governance: writes stay behind approval gates; this week may add reads or planning artifacts only unless the calendar says otherwise.

## Decision

We adopt **Q1 retrospective + design challenge** for this stage:

Freeze v1 patterns and publish a design challenge before multi-agent work.

Operational detail: Quarter retros inspect Acme v1: what shipped, what broke in mock drills, and the 10× returns challenge.

## Alternatives considered

| Option | Pros | Cons |
|--------|------|------|
| Skip retrospective | Saves a week | v2 priorities become guesswork |
| Full rewrite | Clean slate | Throws away measured v1 learnings |
| Measure + challenge (this ADR) | Informs v2 backlog | Timeboxed facilitator effort |

## When NOT to use

- A simpler published pattern (w01–w14) already meets the measured quality bar.
- Compliance requires a fully deterministic path with zero generative branching.
- Observability cannot attribute failures to a step in this pattern.
- The team has not defined rollback for skipping measurement.

## Consequences

### Positive

- Teachable increment on the Acme spine with pytest coverage.
- Cloud mapping focus: Quarter round-up.
- Aligns with corpus guidance summarized in the brief.

### Negative / risks

- Skipping measurement — you cannot prioritize v2 without v1 golden sets.
- Additional surfaces to monitor compared with the prior week.
- Evaluation sets must expand to cover the new control shape.

## Failure modes

- **Primary:** Skipping measurement — you cannot prioritize v2 without v1 golden sets.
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
- Q1 retrospective + design challenge may add one or more serial steps versus the prior week — budget accordingly.

## Research grounding

- Golden set eval basics — offline accuracy before v2
- Design challenge facilitation — architecture review formats

## Open questions

- Vendor feature names change frequently — verify AWS and Azure docs before production.
- No single canonical benchmark for this pattern on Acme-sized traffic — build a week-specific golden set.

## Decision summary

Freeze v1 patterns and publish a design challenge before multi-agent work. Measure Skipping measurement before widening permissions.
