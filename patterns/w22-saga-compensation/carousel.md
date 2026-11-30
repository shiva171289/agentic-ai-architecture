# Carousel — w22

1. Problem on the Acme desk: Acme saga refunds payment then cancels shipment on inventory failure.
2. Pattern: Saga & compensation
3. Decision: Model refund + reship as saga with explicit undo for payment capture.
4. Failure mode to design against: Partial refund without compensation — money and inventory diverge.
5. AWS / Azure: see cloud-mapping.md
6. Try it: patterns/w22-saga-compensation/code
7. Next lesson on the course map
