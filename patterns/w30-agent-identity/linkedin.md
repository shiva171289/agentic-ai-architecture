# LinkedIn — w30 agent-identity

## Post A — Pattern

**Hook:** A shared execution role makes the audit log useless. Every action traces to "the platform", not the agent that took it.

**Body:**

- Give each agent its own non-human principal — not a pooled identity, not one shared role.
- Authenticate with short-lived, keyless credentials via federation (OIDC / workload identity federation). No static API key in config.
- Make the agent's principal the audit actor on every call: which agent acted, on whose behalf, this session.
- AWS: a per-agent IAM principal, IAM OIDC + STS for keyless federation, CloudTrail for the actor.
- Azure: a per-agent Entra managed identity, workload identity federation, Application Insights + Entra sign-in logs.
- An identity is only a control where a relying party enforces it.

**Diagram:** architecture diagram attached (exported from `diagram.mmd`); carousel slide list in the repo.

**CTA:** full lesson on the blog (link in the first comment).

---

## Post B — Opinion

**Thesis:** Per-agent identity improves auditability — but "who acted" and "was this action safe" are two different questions.

**Body:**

- **AWS:** a per-agent IAM role with keyless OIDC/STS federation, recorded in CloudTrail. **Azure:** a managed identity per agent with Entra workload identity federation, logged in Application Insights. The named products *AgentCore Identity* and *Entra Agent ID* aren't in this corpus window — open question.
- The catch: keyless federation re-centralizes trust in the identity provider — a new availability dependency to design and monitor.
- **Discussion:** when an agent misuses a permission it legitimately holds, is the root cause the identity layer, or a business-logic gap no identity model can catch?

**First comment:** link to the blog post.

---

## Comment starters

1. Where have you seen per-agent identity actually enforced downstream, not just minted upstream?
2. Is keyless federation worth the dependency it adds on the identity provider's uptime?
3. Do you track exfiltration risk from an agent's read scope, or only from its writes?
