## Week 11 snapshot (Acme Support Platform)

**Pattern:** MCP servers — MCP turns tools into discoverable servers with manifests instead of hard-coded imports.

### Try it

```bash
git fetch --tags
git checkout stage-w11
cd projects/acme-support && uv sync --extra dev && uv run pytest
```

Pattern sample: `patterns/w11-mcp-servers/code`

### Learn

- Blog: [Week 11 — MCP servers](https://shiva171289.github.io/agentic-ai-architecture/blog/w11-mcp-servers/)
- Acme spine: [projects/acme-support](https://github.com/shiva171289/agentic-ai-architecture/tree/stage-w11/projects/acme-support)

Synthetic data only; mock LLM; learning material.
