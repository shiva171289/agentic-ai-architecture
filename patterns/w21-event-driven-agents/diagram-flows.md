# Diagram flows — w21

| Flow | Behavior |
|------|----------|
| Happy path | Event-driven agents wake on bus events instead of chat turns only. |
| Failure path | Double processing without idempotent consumers. |
| Acme stage | Acme subscribes support automations to ticket-created events. |

Walk each box in `diagram.mmd` in the blog **Architecture** section. AWS and Azure deployment views are in Mermaid comments.
