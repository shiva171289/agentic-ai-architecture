# Diagram flows — w30

Named flows for the Acme agent-identity plane. Walk each box in `diagram.mmd` in the blog **Architecture** section.

| Flow | Behavior |
|------|----------|
| Happy path | The supervisor routes to a specialist; the specialist federates a short-lived, keyless credential bound to its own principal; the call reaches the resource under that principal; the audit log records the actor, the caller, and the session. |
| Per-agent attribution | Two specialists act on the same ticket. Each call is logged with a different `actor` (`acme.agent.policy`, `acme.agent.refund`), so a trace names the caller instead of "the platform did it". |
| Per-caller identity | Where the action is per-user, the agent acts with the caller's identity via per-user OAuth rather than a shared service credential (#128). |
| Keyless federation | No long-lived key sits in agent config; the workload identity is exchanged for a short-lived token. The static API key in config is the anti-pattern this replaces (#363). |
| Credential expiry / revocation | The credential is short-lived and bound to the agent's principal. On expiry the next call re-federates; on revocation the call fails at authentication, before authorization (#248). |
| Refresh failure | A transient token-refresh failure does not halt the agent: the cache keeps serving the last good credential until a delayed retry succeeds (#309). |
| Identity with no relying party | The agent holds a unique principal, but a downstream tool still accepts one over-broad service account. The work bought attribution and nothing else — re-point the resource at per-agent principals (#54). |
| Identity sprawl | Principals are minted per agent, version, and experiment and never expired (#143). The registry and lifecycle controls (#8) are the deprovision path. |
| Acme stage | Each specialist (supervisor, policy, logistics, refund) acts as its own non-human principal; every call is attributable to the agent, not a shared execution role. |
