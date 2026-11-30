# ADR — Multi-agent reference architecture

**Status:** accepted  
**Week:** w26

## Context

w15–w25 introduced supervisors, bus, memory, MCP, sagas.

Acme documents the full multi-agent support map and pins v2 tag.

Constraints for Acme Support:

- Latency: stay within the existing p95 budget for tier-1 replies unless the pattern adds explicit async paths.
- Cost: every extra model call or orchestration step must be attributable in traces.
- Evaluation: golden sets must name which step failed, not only final answer quality.
- Governance: writes stay behind approval gates; this week may add reads or planning artifacts only unless the calendar says otherwise.

## Decision

We adopt **Multi-agent reference architecture** for this stage:

Publish end-to-end map for Acme v2 before production-hardening weeks.

Operational detail: v2 reference architecture maps supervisors, buses, memory, MCP, and observability.

## Alternatives considered

| Option | Pros | Cons |
|--------|------|------|
| Per-team diagrams only | Fast locally | No integration view for security review |
| Buy managed suite only | Less glue code | Locks architecture to one vendor narrative |
| Reference map (this ADR) | Onboarding and audit artifact | Must assign owner per box |

## When NOT to use

- A simpler published pattern (w01–w26) already meets the measured quality bar.
- Compliance requires a fully deterministic path with zero generative branching.
- Observability cannot attribute failures to a step in this pattern.
- The team has not defined rollback for diagram without ownership.

## Consequences

### Positive

- Teachable increment on the Acme spine with pytest coverage.
- Cloud mapping focus: End-to-end map.
- Aligns with corpus guidance summarized in the brief.

### Negative / risks

- Diagram without ownership — no team maintains each box.
- Additional surfaces to monitor compared with the prior week.
- Evaluation sets must expand to cover the new control shape.

## Failure modes

- **Primary:** Diagram without ownership — no team maintains each box.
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
- Multi-agent reference architecture may add one or more serial steps versus the prior week — budget accordingly.

## Research grounding

- Enterprise agent reference architectures (AWS/Azure well-architected lenses)
- NIST AI RMF for multi-agent ownership

## Open questions

- Vendor feature names change frequently — verify AWS and Azure docs before production.
- No single canonical benchmark for this pattern on Acme-sized traffic — build a week-specific golden set.

## Decision summary

Publish end-to-end map for Acme v2 before production-hardening weeks. Measure Diagram without ownership before widening permissions.
