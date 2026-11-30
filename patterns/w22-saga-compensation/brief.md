# Brief — w22

**Pattern:** Saga & compensation  
**Level:** Practitioner  
**Mapping focus:** Step Functions sagas

## Problem

Acme saga refunds payment then cancels shipment on inventory failure.

## Hook

Sagas pair forward steps with compensating actions when a step fails.

## Decision thrust

Model refund + reship as saga with explicit undo for payment capture.

## Top failure mode

Partial refund without compensation — money and inventory diverge.

## Sources to verify (web / corpus)

- Microservices sagas — forward + compensate
- AWS Step Functions saga pattern docs

## Out of scope this week

Production hardening (w28+), multi-cloud reference (w51), and ERP integrations (w41+).
