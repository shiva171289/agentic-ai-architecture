# Brief — w21

**Pattern:** Event-driven agents  
**Level:** Practitioner  
**Mapping focus:** EventBridge vs Event Grid

## Problem

Acme subscribes support automations to ticket-created events.

## Hook

Event-driven agents wake on bus events instead of chat turns only.

## Decision thrust

Trigger workflow when `ticket.created` fires with severity metadata.

## Top failure mode

Double processing without idempotent consumers.

## Sources to verify (web / corpus)

- AWS EventBridge agent trigger patterns
- Azure Event Grid idempotent consumers

## Out of scope this week

Production hardening (w28+), multi-cloud reference (w51), and ERP integrations (w41+).
