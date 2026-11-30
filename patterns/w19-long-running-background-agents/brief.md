# Brief — w19

**Pattern:** Long-running background agents  
**Level:** Practitioner  
**Mapping focus:** Checkpoints / events

## Problem

Acme case agent resumes order investigation after worker restart.

## Hook

Background agents checkpoint progress and resume after restarts.

## Decision thrust

Run durable case agents with explicit checkpoint after each external call.

## Top failure mode

Duplicate side effects after replay without idempotent tools.

## Sources to verify (web / corpus)

- AWS Lambda durable functions / checkpointing — verify
- Bedrock long-running sessions on AgentCore
- Azure Durable Entities for agent state

## Out of scope this week

Production hardening (w28+), multi-cloud reference (w51), and ERP integrations (w41+).
