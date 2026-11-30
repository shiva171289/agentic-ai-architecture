# Brief — w09

**Pattern:** Agent or workflow? (decision framework)  
**Level:** Foundation  
**Mapping focus:** Decision criteria

## Problem

Acme architects a decision matrix: refunds over $500 need workflow; lookups stay agentic.

## Hook

Not every ticket needs an agent. Score the request and pick workflow or agent up front.

## Decision thrust

Document explicit criteria (tool count, branching, human approvals) before defaulting to agents.

## Top failure mode

Agent for a job that is a static checklist — unpredictable cost.

## Sources to verify (web / corpus)

- Anthropic — workflows have predefined code paths; agents direct their own process
- AWS prescriptive guidance on when to use Step Functions vs autonomous agents
- Microsoft Learn — choose deterministic workflow vs agentic extension

## Out of scope this week

Production hardening (w28+), multi-cloud reference (w51), and ERP integrations (w41+).
