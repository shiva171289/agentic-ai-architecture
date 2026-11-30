## Week 21 snapshot (Acme Support Platform)

**Pattern:** Event-driven agents — Event-driven agents wake on bus events instead of chat turns only.

### Try it

```bash
git fetch --tags
git checkout stage-w21
cd projects/acme-support && uv sync --extra dev && uv run pytest
```

Pattern sample: `patterns/w21-event-driven-agents/code`

### Learn

- Blog: [Week 21 — Event-driven agents](https://shiva171289.github.io/agentic-ai-architecture/blog/w21-event-driven-agents/)
- Acme spine: [projects/acme-support](https://github.com/shiva171289/agentic-ai-architecture/tree/stage-w21/projects/acme-support)

Synthetic data only; mock LLM; learning material.
