# Diagram flows — w01 augmented LLM

| Flow | Purpose |
|------|---------|
| Happy path | User question → retrieve → LLM answer with citations |
| Bad retrieval | Empty/wrong snippets → model must say "I don't know" |
| Tool path (future) | Orchestrator invokes scoped tool after answer policy allows |

Primary source: `diagram.mmd` (logical view). AWS/Azure deployment notes are in `%%` comment sections of the same file.