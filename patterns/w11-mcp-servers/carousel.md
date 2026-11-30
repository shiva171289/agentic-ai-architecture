# Carousel — w11

1. Problem on the Acme desk: Acme maintains a small MCP registry: orders (read), policies (read), tickets (write…
2. Pattern: MCP servers
3. Decision: Register order and CRM capabilities as MCP resources behind a gateway.
4. Failure mode to design against: Shadow servers — unreviewed MCP endpoints in production.
5. AWS / Azure: see cloud-mapping.md
6. Try it: patterns/w11-mcp-servers/code
7. Next lesson on the course map
