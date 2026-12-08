# Diagram flows — w27

Named flows for the Acme v2 fleet at 3× scale. Walk each box in `diagram.mmd` in the blog **Architecture** section.

| Flow | Behavior |
|------|----------|
| Happy path | Ingress routes to a specialist through the supervisor; the blackboard holds shared state; the refund/reship saga resolves and the human gate approves a high-value write; observability records every step. |
| Seam failure | A specialist returns a plausible-but-wrong result; the blackboard serves it to the next reader; a resumed case fails schema validation on its checkpoint. |
| Cost runaway | A loop spends tokens across thousands of runs; with no per-agent cost view the spend climbs until a fleet cost signal or burn-rate alert catches it. |
| Shared-state poisoning | One bad write to the blackboard, memory, or knowledge graph is served to every agent that reads it — a single error becomes a fleet-wide blast radius. |
| Fleet governance | The registry lists every agent with an owner and a metric, flags shadow agents, and supports one-click quarantine. |
| Acme stage | Retire the v2 doubts: catalogue the multi-agent failure modes at scale and publish the design challenge. |
