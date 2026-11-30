# LinkedIn — w22

## Post A (pattern)

Hook: Sagas pair forward steps with compensating actions when a step fails.

- Model refund + reship as saga with explicit undo for payment capture.
- Acme: Acme saga refunds payment then cancels shipment on inventory failure.
- Failure mode: Partial refund without compensation — money and inventory diverge.
- Diagram: patterns/w22-saga-compensation/diagram.mmd

CTA: full lesson on the blog (link in first comment).

## Post B (opinion)

Most teams adopt Saga & compensation before they can attribute failures per step. Measure the failure mode first, then widen permissions.
