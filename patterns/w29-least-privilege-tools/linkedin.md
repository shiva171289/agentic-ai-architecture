# LinkedIn — w29

## Post A — Pattern

**Hook:** Giving every agent full tool access is like handing contractors master keys: convenient, until it isn't. When an agent is hijacked, its reach is the reach of the role behind it.

**Body:**

- Map each agent role to a minimal tool set. Acme Support now scopes its supervisor, policy, order, and refund agents to distinct identities instead of one shared execution role.
- Enforce the scope at the resource layer, not in the prompt. A permission written in an editable context window is not a boundary.
- Scope reads, not only writes. A broad read grant can return every tenant's row — retrieval is an exfiltration surface too.
- Right-size over time. Use an unused-access analyzer (AWS IAM) and Entra access reviews to find permissions to remove.
- Expect the tuning loop: an over-tight role denies legitimate calls, and a model that retries blindly turns a security win into an availability incident.

**Diagram:** architecture diagram attached (exported from `diagram.mmd`).

**CTA:** full lesson on the blog (link in the first comment).

---

## Post B — Opinion

**Thesis:** Per-agent identity improves auditability, but it does not guarantee safe actions. "Who acted" and "was this action safe" are two different questions.

**Body:**

- **AWS:** a per-agent IAM role plus Lake Formation row filtering enforces the caller's scope; CloudTrail records who did what.
- **Azure:** managed identities, APIM policy, and Key Vault cover the same shape — assembled rather than one console. Azure RBAC *for agents* still has no clear pattern.
- **Discussion:** when an agent misuses a permission it legitimately holds, is the root cause an over-broad role, or a business-logic decision that no permission model can catch?

**First comment:** link to the blog post.

---

## Comment starters

1. How do you keep least privilege workable when an agent's scope changes frequently?
2. Have you seen an over-tight role cause a production availability incident rather than improve security?
3. Do you track exfiltration risk from read-only agent roles, or only from write roles?
