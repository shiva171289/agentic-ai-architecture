# Diagram flows — w25

| Flow | Behavior |
|------|----------|
| Happy path | Knowledge-graph RAG traverses product–symptom–policy edges before generation. |
| Failure path | Graph stale — correct traversal, wrong policy node. |
| Acme stage | Acme links Widget Pro symptoms to return policy nodes. |

Walk each box in `diagram.mmd` in the blog **Architecture** section. AWS and Azure deployment views are in Mermaid comments.
