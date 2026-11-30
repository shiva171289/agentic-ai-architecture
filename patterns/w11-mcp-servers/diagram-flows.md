# Diagram flows — w11

| Flow | Behavior |
|------|----------|
| Happy path | MCP turns tools into discoverable servers with manifests instead of hard-coded imports. |
| Failure path | Shadow servers — unreviewed MCP endpoints in production. |
| Acme stage | Acme maintains a small MCP registry: orders (read), policies (read), tickets (write gated). |

Walk each box in `diagram.mmd` in the blog **Architecture** section. AWS and Azure deployment views are in Mermaid comments.
