# Diagram flows — w22

| Flow | Behavior |
|------|----------|
| Happy path | Sagas pair forward steps with compensating actions when a step fails. |
| Failure path | Partial refund without compensation — money and inventory diverge. |
| Acme stage | Acme saga refunds payment then cancels shipment on inventory failure. |

Walk each box in `diagram.mmd` in the blog **Architecture** section. AWS and Azure deployment views are in Mermaid comments.
