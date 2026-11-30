## Week 20 snapshot (Acme Support Platform)

**Pattern:** Agent-to-agent (A2A) — Agent-to-agent messages need schemas, correlation IDs, and timeouts.

### Try it

```bash
git fetch --tags
git checkout stage-w20
cd projects/acme-support && uv sync --extra dev && uv run pytest
```

Pattern sample: `patterns/w20-a2a-protocol/code`

### Learn

- Blog: [Week 20 — Agent-to-agent (A2A)](https://shiva171289.github.io/agentic-ai-architecture/blog/w20-a2a-protocol/)
- Acme spine: [projects/acme-support](https://github.com/shiva171289/agentic-ai-architecture/tree/stage-w20/projects/acme-support)

Synthetic data only; mock LLM; learning material.
