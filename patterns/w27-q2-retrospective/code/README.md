# w27-q2-retrospective pattern code

Mock-mode sample for the **Q2 retrospective + design challenge**: a fleet
failure-mode catalogue with one metric per agent and a single induced failure
(a game-day drill). Cloud-agnostic core, AWS and Azure adapter stubs, mock LLM.

Run:

```bash
cd code
uv sync --extra dev
uv run pytest
```

No API keys required.
