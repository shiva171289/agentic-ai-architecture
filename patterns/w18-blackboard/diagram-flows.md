# Diagram flows — w18

| Flow | Behavior |
|------|----------|
| Happy path | A blackboard is shared mutable state that specialists read and write under locks. |
| Failure path | Race conditions — two agents overwrite conclusions. |
| Acme stage | Acme blackboard tracks refund case 7041 with append-only evidence log. |

Walk each box in `diagram.mmd` in the blog **Architecture** section. AWS and Azure deployment views are in Mermaid comments.
