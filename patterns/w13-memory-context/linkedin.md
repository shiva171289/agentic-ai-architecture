# LinkedIn — w13

## Post A (pattern)

Hook: Memory engineering is what you keep, what you forget, and what you summarize.

- Store customer thread summary + last N messages; summarize when token budget is exceeded.
- Acme: Acme persists thread summary for returning customers on the support portal.
- Failure mode: Unbounded context — cost and hallucinated history.
- Diagram: patterns/w13-memory-context/diagram.mmd

CTA: full lesson on the blog (link in first comment).

## Post B (opinion)

Most teams adopt Memory & context engineering before they can attribute failures per step. Measure the failure mode first, then widen permissions.
