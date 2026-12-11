# w28-prompt-injection-defense pattern code

Mock-mode sample for **prompt injection defense**: sanitize untrusted input at
the boundary (ingress), then gate every proposed tool call against intent before
execution (egress). Cloud-agnostic core, AWS and Azure adapter stubs, mock LLM.

Run:

```bash
cd code
uv sync --extra dev
uv run pytest
```

No API keys required.
