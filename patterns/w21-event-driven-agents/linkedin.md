# LinkedIn — w21

## Post A (pattern)

Hook: Event-driven agents wake on bus events instead of chat turns only.

- Trigger workflow when `ticket.created` fires with severity metadata.
- Acme: Acme subscribes support automations to ticket-created events.
- Failure mode: Double processing without idempotent consumers.
- Diagram: patterns/w21-event-driven-agents/diagram.mmd

CTA: full lesson on the blog (link in first comment).

## Post B (opinion)

Most teams adopt Event-driven agents before they can attribute failures per step. Measure the failure mode first, then widen permissions.
