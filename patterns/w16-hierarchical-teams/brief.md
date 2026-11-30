# Brief — w16

**Pattern:** Hierarchical teams  
**Level:** Practitioner  
**Mapping focus:** Nested orchestration

## Problem

Acme nests WarrantyDispute under Supervisor with a single escalation ID.

## Hook

Nested teams mirror org charts: lead agent, domain agents, and shared escalation paths.

## Decision thrust

Model warranty disputes as a sub-team under the support supervisor.

## Top failure mode

Circular handoffs between peers without a lead.

## Sources to verify (web / corpus)

- CrewAI hierarchical process — lead delegates to roles
- Microsoft multi-agent nested orchestration docs

## Out of scope this week

Production hardening (w28+), multi-cloud reference (w51), and ERP integrations (w41+).
