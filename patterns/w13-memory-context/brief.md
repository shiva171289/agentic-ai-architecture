# Brief — w13

**Pattern:** Memory & context engineering  
**Level:** Foundation  
**Mapping focus:** AgentCore Memory vs Foundry threads

## Problem

Acme persists thread summary for returning customers on the support portal.

## Hook

Memory engineering is what you keep, what you forget, and what you summarize.

## Decision thrust

Store customer thread summary + last N messages; summarize when token budget is exceeded.

## Top failure mode

Unbounded context — cost and hallucinated history.

## Sources to verify (web / corpus)

- Letta / memory engineering blog posts — summarize and trim
- AWS AgentCore Memory — verify product name
- Azure Foundry thread stores — verify limits

## Out of scope this week

Production hardening (w28+), multi-cloud reference (w51), and ERP integrations (w41+).
