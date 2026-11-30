# Brief — w24

**Pattern:** Human-in-the-loop  
**Level:** Practitioner  
**Mapping focus:** Approval workflows

## Problem

Acme queues $2k refund recommendations for manager approve/deny.

## Hook

Humans approve high-impact actions; agents prepare the packet.

## Decision thrust

Require approval for refunds above threshold with audit trail.

## Top failure mode

Approval UI without structured payload — humans re-research.

## Sources to verify (web / corpus)

- Human-in-the-loop ML ops patterns applied to refunds
- Amazon A2I-style review queues — analog

## Out of scope this week

Production hardening (w28+), multi-cloud reference (w51), and ERP integrations (w41+).
