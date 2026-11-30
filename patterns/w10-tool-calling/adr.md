# ADR — Tool calling

**Status:** accepted  
**Week:** w10

## Context

w07–w09 defined when agents run; this week hardens the tool contract.

Acme wires read-only order lookup with explicit allowlist and argument validation.

Constraints for Acme Support:

- Latency: stay within the existing p95 budget for tier-1 replies unless the pattern adds explicit async paths.
- Cost: every extra model call or orchestration step must be attributable in traces.
- Evaluation: golden sets must name which step failed, not only final answer quality.
- Governance: writes stay behind approval gates; this week may add reads or planning artifacts only unless the calendar says otherwise.

## Decision

We adopt **Tool calling** for this stage:

Expose `get_order_status` as the first write-free tool with strict schema validation.

Operational detail: Tool calling is the contract layer: typed names, JSON schema, and a pre-execution check.

## Alternatives considered

| Option | Pros | Cons |
|--------|------|------|
| Single augmented call (w01) | Lowest latency and cost | Cannot express this control shape |
| Fixed workflow only | Deterministic and auditable | Cannot handle open-ended branch points |
| Full multi-agent fleet (w26) | Covers complex domains | Premature before measuring simpler path |
| This week's pattern | Matches Acme stage need | More moving parts to operate and eval |

## When NOT to use

- A simpler published pattern (w01–w10) already meets the measured quality bar.
- Compliance requires a fully deterministic path with zero generative branching.
- Observability cannot attribute failures to a step in this pattern.
- The team has not defined rollback for model invents parameters.

## Consequences

### Positive

- Teachable increment on the Acme spine with pytest coverage.
- Cloud mapping focus: Lambda vs Functions.
- Aligns with corpus guidance summarized in the brief.

### Negative / risks

- Model invents parameters — blocked only if schema check is enforced in code.
- Additional surfaces to monitor compared with the prior week.
- Evaluation sets must expand to cover the new control shape.

## Failure modes

- **Primary:** Model invents parameters — blocked only if schema check is enforced in code.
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
- Tool calling may add one or more serial steps versus the prior week — budget accordingly.

## Research grounding

- OpenAI function calling / tool use schema docs
- Gorilla — API hallucination risk
- Bedrock Converse API toolConfig — verify parameter

## Open questions

- Vendor feature names change frequently — verify AWS and Azure docs before production.
- No single canonical benchmark for this pattern on Acme-sized traffic — build a week-specific golden set.

## Decision summary

Expose `get_order_status` as the first write-free tool with strict schema validation. Measure Model invents parameters before widening permissions.
