# Diagram flows — w10

| Flow | Behavior |
|------|----------|
| Happy path | Tool calling is the contract layer: typed names, JSON schema, and a pre-execution check. |
| Failure path | Model invents parameters — blocked only if schema check is enforced in code. |
| Acme stage | Acme wires read-only order lookup with explicit allowlist and argument validation. |

Walk each box in `diagram.mmd` in the blog **Architecture** section. AWS and Azure deployment views are in Mermaid comments.
