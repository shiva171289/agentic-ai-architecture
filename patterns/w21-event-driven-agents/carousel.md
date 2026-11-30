# Carousel — w21

1. Problem on the Acme desk: Acme subscribes support automations to ticket-created events.
2. Pattern: Event-driven agents
3. Decision: Trigger workflow when `ticket.created` fires with severity metadata.
4. Failure mode to design against: Double processing without idempotent consumers.
5. AWS / Azure: see cloud-mapping.md
6. Try it: patterns/w21-event-driven-agents/code
7. Next lesson on the course map
