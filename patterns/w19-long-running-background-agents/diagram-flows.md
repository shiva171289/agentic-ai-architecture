# Diagram flows — w19

| Flow | Behavior |
|------|----------|
| Happy path | Background agents checkpoint progress and resume after restarts. |
| Failure path | Duplicate side effects after replay without idempotent tools. |
| Acme stage | Acme case agent resumes order investigation after worker restart. |

Walk each box in `diagram.mmd` in the blog **Architecture** section. AWS and Azure deployment views are in Mermaid comments.
