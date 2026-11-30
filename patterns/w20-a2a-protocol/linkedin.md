# LinkedIn — w20

## Post A (pattern)

Hook: Agent-to-agent messages need schemas, correlation IDs, and timeouts.

- Post typed messages between PolicyAgent and LogisticsAgent APIs.
- Acme: Acme defines `RequestParts` and `PartsQuote` message contracts.
- Failure mode: Untyped strings — agents misparse each other's outputs.
- Diagram: patterns/w20-a2a-protocol/diagram.mmd

CTA: full lesson on the blog (link in first comment).

## Post B (opinion)

Most teams adopt Agent-to-agent (A2A) before they can attribute failures per step. Measure the failure mode first, then widen permissions.
