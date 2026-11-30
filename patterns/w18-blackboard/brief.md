# Brief — w18

**Pattern:** Blackboard  
**Level:** Practitioner  
**Mapping focus:** Shared state store

## Problem

Acme blackboard tracks refund case 7041 with append-only evidence log.

## Hook

A blackboard is shared mutable state that specialists read and write under locks.

## Decision thrust

Use a refund investigation board storing evidence, hypotheses, and status.

## Top failure mode

Race conditions — two agents overwrite conclusions.

## Sources to verify (web / corpus)

- Blackboard architecture (AI classical)
- Shared state in multi-agent refund investigations

## Out of scope this week

Production hardening (w28+), multi-cloud reference (w51), and ERP integrations (w41+).
