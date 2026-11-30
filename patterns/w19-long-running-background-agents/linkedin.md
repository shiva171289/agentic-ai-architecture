# LinkedIn — w19

## Post A (pattern)

Hook: Background agents checkpoint progress and resume after restarts.

- Run durable case agents with explicit checkpoint after each external call.
- Acme: Acme case agent resumes order investigation after worker restart.
- Failure mode: Duplicate side effects after replay without idempotent tools.
- Diagram: patterns/w19-long-running-background-agents/diagram.mmd

CTA: full lesson on the blog (link in first comment).

## Post B (opinion)

Most teams adopt Long-running background agents before they can attribute failures per step. Measure the failure mode first, then widen permissions.
