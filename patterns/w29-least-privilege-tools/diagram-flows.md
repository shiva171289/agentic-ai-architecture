# Diagram flows — w29

Named flows for the Acme least-privilege tool surface. Walk each box in `diagram.mmd` in the blog **Architecture** section.

| Flow | Behavior |
|------|----------|
| Happy path | The supervisor routes to a specialist; the specialist proposes an in-scope call; the decision point authorizes it at the resource that owns the tool; the resource applies the caller's read scope; the verdict is logged. |
| Hijacked agent proposes an out-of-scope tool | A compromised agent proposes a call its role cannot reach (a refund agent asking for `update_order`); the enforcement layer denies it before it reaches the resource and records the denial. |
| Over-tight role denies a legitimate call | A correctly-scoped role still lacks a tool it needs; the valid call is denied; the denial metric surfaces it and the scope is tuned — an availability signal, not only a security one. |
| Read scoping under the caller's role | The query runs under the caller's role, so the resource returns only that tenant's rows — a shared read grant never returns everyone's data. |
| In-scope write waits on the approval gate | A write the role is scoped to still passes through the w24 approval gate before it runs; scope bounds reach, approval bounds impact. |
| Credential expiry / revocation | Credentials are short-lived and bound to the agent's identity; on expiry or revocation later calls fail at authentication, not authorization. |
| Audit verdict | Every call is logged with the caller, the role, and the decision, so a trace shows which step denied a call rather than only whether the answer was good. |
| Acme stage | Each specialist (supervisor, policy, logistics, refund) gets only its role's tools; the shared execution role is removed and the scope is enforced at the resource. |
