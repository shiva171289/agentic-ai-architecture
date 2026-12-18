# w29-least-privilege-tools pattern code

Mock-mode sample for **least-privilege tools**: scope each specialist role to
the smallest tool set that does its job, then authorize every call in the layer
that owns the resource — outside the model. Cloud-agnostic core, AWS and Azure
adapter stubs, mock LLM.

Run:

```bash
cd code
uv sync --extra dev
uv run pytest
```

No API keys required.

## What it shows

- `PolicyDecisionPoint` binds a role to a tool surface and decides each call.
  The model never holds the permission.
- The same tool is in-scope for one role and out-of-scope for another
  (`update_order` is allowed for `order`, denied for `policy`).
- `read_scope(role)` returns the row predicate the resource applies, so a broad
  read grant cannot return every tenant's row.
- `right_size(...)` reports unused (over-granted) and denied (under-granted)
  access — the tuning loop that makes least privilege an ongoing measure.

## Layout

- `core/llm.py` — mock LLM; proposes a call, never decides permission
- `core/pattern.py` — roles, tool-to-resource map, policy decision point, right-sizing
- `aws/` — IAM role, AgentCore Gateway / Policy, Lake Formation read scope stubs
- `azure/` — Entra assigned identity, APIM policy gate, Key Vault credential stubs
- `tests/` — pytest, no API keys
