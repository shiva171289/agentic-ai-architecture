# Diagram flows — w23

| Flow | Behavior |
|------|----------|
| Happy path | Durable execution engines persist orchestration state across process crashes. |
| Failure path | In-memory only state — replay from step one duplicates charges. |
| Acme stage | Acme stores saga cursor in durable store between Lambda invocations. |

Walk each box in `diagram.mmd` in the blog **Architecture** section. AWS and Azure deployment views are in Mermaid comments.
