# Carousel — w30

1. **The question w29 left open.** W29 scoped *what* each agent may do. But a scope is only enforceable if the resource can tell *which* agent is calling. W30 asks: who is the agent when it acts?
2. **The pattern.** Give every agent its own non-human principal, authenticate it with a short-lived, keyless, federated credential, and make that principal the audit actor on every call — enforced outside the agent, not in its config.
3. **One shared role is the bug.** A shared execution role collapses every agent into one identity, so every log line says "the platform did it" and no denial is attributable to a caller.
4. **Keyless, not a static key.** Exchange a workload identity the platform already trusts for a short-lived token. A long-lived API key in agent config is the anti-pattern this replaces.
5. **Short-lived and revocable.** Scope includes duration, not only breadth: credentials expire and can be revoked from the console without redeploying the agent.
6. **AWS vs Azure.** AWS: per-agent IAM principal, OIDC + STS federation, CloudTrail actor. Azure: Entra managed identity per agent, workload identity federation, Application Insights + Entra logs. The named products *AgentCore Identity* and *Entra Agent ID* are **not in this corpus window** — open question.
7. **An identity is only useful if something trusts it.** Unique credentials every downstream tool ignores buy attribution and nothing else. Budget for re-pointing the resources, and treat the IdP as a new availability dependency to monitor. Next: w31 — MCP gateways.
