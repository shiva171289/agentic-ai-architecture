# Brief — w11

**Pattern:** MCP servers  
**Level:** Foundation  
**Mapping focus:** AgentCore Gateway vs APIM MCP

## Problem

Acme maintains a small MCP registry: orders (read), policies (read), tickets (write gated).

## Hook

MCP turns tools into discoverable servers with manifests instead of hard-coded imports.

## Decision thrust

Register order and CRM capabilities as MCP resources behind a gateway.

## Top failure mode

Shadow servers — unreviewed MCP endpoints in production.

## Sources to verify (web / corpus)

- Model Context Protocol specification — modelcontextprotocol.io
- Anthropic MCP announcement and security guidance
- AWS AgentCore Gateway MCP patterns — verify docs

## Out of scope this week

Production hardening (w28+), multi-cloud reference (w51), and ERP integrations (w41+).
