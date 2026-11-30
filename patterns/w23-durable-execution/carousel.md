# Carousel — w23

1. Problem on the Acme desk: Acme stores saga cursor in durable store between Lambda invocations.
2. Pattern: Durable execution
3. Decision: Checkpoint saga steps in the orchestrator, not only in agent memory.
4. Failure mode to design against: In-memory only state — replay from step one duplicates charges.
5. AWS / Azure: see cloud-mapping.md
6. Try it: patterns/w23-durable-execution/code
7. Next lesson on the course map
