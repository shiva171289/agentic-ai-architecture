# Brief — w23

**Pattern:** Durable execution  
**Level:** Practitioner  
**Mapping focus:** Checkpoints / Durable Functions

## Problem

Acme stores saga cursor in durable store between Lambda invocations.

## Hook

Durable execution engines persist orchestration state across process crashes.

## Decision thrust

Checkpoint saga steps in the orchestrator, not only in agent memory.

## Top failure mode

In-memory only state — replay from step one duplicates charges.

## Sources to verify (web / corpus)

- Durable Functions deterministic replay
- Temporal / Step Functions comparison — verify current

## Out of scope this week

Production hardening (w28+), multi-cloud reference (w51), and ERP integrations (w41+).
