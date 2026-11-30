## Week 22 snapshot (Acme Support Platform)

**Pattern:** Saga & compensation — Sagas pair forward steps with compensating actions when a step fails.

### Try it

```bash
git fetch --tags
git checkout stage-w22
cd projects/acme-support && uv sync --extra dev && uv run pytest
```

Pattern sample: `patterns/w22-saga-compensation/code`

### Learn

- Blog: [Week 22 — Saga & compensation](https://shiva171289.github.io/agentic-ai-architecture/blog/w22-saga-compensation/)
- Acme spine: [projects/acme-support](https://github.com/shiva171289/agentic-ai-architecture/tree/stage-w22/projects/acme-support)

Synthetic data only; mock LLM; learning material.
