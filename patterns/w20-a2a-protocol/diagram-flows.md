# Diagram flows — w20

| Flow | Behavior |
|------|----------|
| Happy path | Agent-to-agent messages need schemas, correlation IDs, and timeouts. |
| Failure path | Untyped strings — agents misparse each other's outputs. |
| Acme stage | Acme defines `RequestParts` and `PartsQuote` message contracts. |

Walk each box in `diagram.mmd` in the blog **Architecture** section. AWS and Azure deployment views are in Mermaid comments.
