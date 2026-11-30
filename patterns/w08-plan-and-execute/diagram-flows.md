# Diagram flows — w08

| Flow | Behavior |
|------|----------|
| Happy path | The planner writes an ordered checklist once; the executor runs each step with fixed tools. |
| Failure path | Plan drift — the executor invents steps not in the approved plan. |
| Acme stage | Acme plans a replacement-parts flow: verify warranty → check inventory → create shipment. |

Walk each box in `diagram.mmd` in the blog **Architecture** section. AWS and Azure deployment views are in Mermaid comments.
