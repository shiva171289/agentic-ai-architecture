# Scenario ladder — w30 agent-identity

List variants for the agent-identity family. Implement **only** this week's row; link to future weeks for the rest.

| Variant | When you need it | This week | Ships |
|---------|------------------|-----------|-------|
| Shared execution role for all agents | Never for attribution — one identity collapses every agent, so no denial names a caller | No | anti-pattern |
| Static API key per agent in config | You want a distinct caller but accept a long-lived secret to rotate and leak | No | anti-pattern |
| **Per-agent principal + short-lived keyless credential + audit actor** | Agents call a resource that must attribute each call to a caller, and a relying party will validate the principal | **Yes** | w30 |
| Per-caller OAuth instead of a service identity | The action is per-user and the platform trusts the human IdP that authenticates the caller | Partial (per-user path in the sample) | w30 |
| MCP gateway | A central tool gateway and policy enforcement | No | w31 |
| Offline evals | A golden set for the identity and audit claims | No | w32 |
| Online evals | Production regression sampling on denials and actor attribution | No | w33 |
| OTel tracing | Trace supervisor → tools, carrying the W30 actor attribute | No | w34 |
| Reliability and fallbacks | Degraded mode when the credential issuer or IdP is unavailable | No | w36 |

## Open questions

- **AgentCore Identity vs Entra Agent ID is not in the corpus.** No entry names either product; the mapping focus is built on adjacent evidence (#5, #38, #248, #363). Fetch the two doc roots before writing the comparison.
- **What is the credential lifetime for an agent session?** CODA says "short-lived" and revocable (#248); #363 says "keyless". Neither gives a TTL, rotation cadence, or max session length — do not invent numbers.
- **How is per-agent identity expressed on the resource side?** The corpus shows the federated principal (#363) and the audit attribution (#248), not the policy form that maps a principal to a scoped role. Open question.
- **Is there a corpus-backed deprovisioning mechanism for agent identities?** #8 names "lifecycle controls" and a registry as a pillar but does not describe deprovisioning.

## Reference

- Topic ladder: [content/topics/](../../content/topics/README.md)
- Acme stage: [07-running-use-case.md](../../docs/roadmap/07-running-use-case.md)
- Diagram: [diagram.mmd](diagram.mmd) · Flows: [diagram-flows.md](diagram-flows.md)
