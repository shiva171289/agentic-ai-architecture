# LinkedIn — w23

## Post A (pattern)

Hook: Durable execution engines persist orchestration state across process crashes.

- Checkpoint saga steps in the orchestrator, not only in agent memory.
- Acme: Acme stores saga cursor in durable store between Lambda invocations.
- Failure mode: In-memory only state — replay from step one duplicates charges.
- Diagram: patterns/w23-durable-execution/diagram.mmd

CTA: full lesson on the blog (link in first comment).

## Post B (opinion)

Most teams adopt Durable execution before they can attribute failures per step. Measure the failure mode first, then widen permissions.
