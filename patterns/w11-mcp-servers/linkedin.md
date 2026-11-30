# LinkedIn — w11

## Post A (pattern)

Hook: MCP turns tools into discoverable servers with manifests instead of hard-coded imports.

- Register order and CRM capabilities as MCP resources behind a gateway.
- Acme: Acme maintains a small MCP registry: orders (read), policies (read), tickets (write gated).
- Failure mode: Shadow servers — unreviewed MCP endpoints in production.
- Diagram: patterns/w11-mcp-servers/diagram.mmd

CTA: full lesson on the blog (link in first comment).

## Post B (opinion)

Most teams adopt MCP servers before they can attribute failures per step. Measure the failure mode first, then widen permissions.
