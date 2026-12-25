# w30-agent-identity pattern code

Mock-mode sample for **agent identity**: give every agent its own non-human
principal, authenticate it with a short-lived, keyless, federated credential,
and make that principal the audit actor on every call. Cloud-agnostic core, AWS
and Azure adapter stubs, mock LLM.

Run:

```bash
cd code
uv sync --extra dev
uv run pytest
```

No API keys required.

## What it shows

- `CredentialIssuer.mint` binds a credential to the agent's **own** principal
  (`acme.agent.refund`), never a shared execution role. The credential is
  `keyless=True` and short-lived by default.
- `mint` fails closed once the principal is `revoke`d — the identity is revoked
  at the issuer, independent of the agent's deployment.
- `AuditLog.record` writes the audit actor line — *which agent acted, on whose
  behalf, this session* — so every call is attributable to a caller.
- `TokenCache` shows refresh resilience: on a transient refresh failure it keeps
  using the cached credential instead of halting the agent.

## Layout

- `core/llm.py` — mock LLM; proposes a call, never holds the identity
- `core/pattern.py` — per-agent principals, keyless credential issuer, audit log, token cache
- `aws/` — per-agent IAM principal, workload-identity federation, CloudTrail audit stubs
- `azure/` — per-agent managed identity, token exchange, Application Insights audit stubs
- `tests/` — pytest, no API keys
