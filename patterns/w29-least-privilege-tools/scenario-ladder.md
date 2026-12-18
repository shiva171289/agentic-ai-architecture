# Scenario ladder — w29 least-privilege-tools

List variants for the least-privilege tools family. Implement **only** this week's row; link to future weeks for the rest.

| Variant | When you need it | This week | Ships |
|---------|------------------|-----------|-------|
| Permission rule in the system prompt | Never for security — a permission in the attacker-editable context is bypassable by construction | No | anti-pattern |
| Static per-tool allowlist (no per-role identity) | Tells you which tools exist, not who may call them; no read scoping | No | superseded |
| **Per-agent scoped roles, enforced at the resource** | Untrusted or hijackable agents share a tool surface and an enforcing layer exists (IAM policy, gateway, database role) | **Yes** | w29 |
| Agent identity | Per-agent verifiable identity and audit actor | No | w30 |
| MCP gateway | Central tool gateway and policy enforcement | No | w31 |
| Offline evals | Golden set for the role scopes and denials | No | w32 |
| Online evals | Production regression sampling and denial metrics | No | w33 |
| OTel tracing | Trace supervisor → tools, including the authorization verdict | No | w34 |
| Reliability and fallbacks | Circuit breaker and degraded mode when the decision point is unavailable | No | w36 |

## Open questions

- Is there a corpus-backed tool-level authorization model for agents? AgentCore Policy's effects are the closest match; the policy language's permission model (roles, scopes, attributes) is not described.
- No published false-positive or denial rate for over-scoped vs under-scoped agent roles. The analyzer exists; the numbers do not.
- How is the per-account IAM role scoped to individual tools in Claude Managed Agents? The corpus does not say, and it is preview.
- Azure RBAC-for-agents has no corpus entry this window. Treat the Azure comparison as an open question.

## Reference

- Topic ladder: [content/topics/](../../content/topics/README.md)
- Acme stage: [07-running-use-case.md](../../docs/roadmap/07-running-use-case.md)
- Diagram: [diagram.mmd](diagram.mmd) · Flows: [diagram-flows.md](diagram-flows.md)
