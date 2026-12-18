# Carousel — w29

1. **The backstop w28 promised.** Sanitizing input and gating intent at the boundary is probabilistic. When something still gets through, the next question is: what is a hijacked agent allowed to do?
2. **The pattern.** Scope each specialist agent to the smallest tool set that does its job, then authorize every call in the layer that owns the resource — not in the prompt.
3. **Scope the role, not the prompt.** A permission rule lives in the attacker-editable context and is bypassable by construction. Bind the tool surface to the agent's identity instead.
4. **Hijacked agent? The call is denied.** A refund agent that proposes `update_order` is refused at the enforcement layer before the call runs. The model never decides permission.
5. **Scope the reads, not only the writes.** Reads run under the caller's role, so a broad read grant cannot return every tenant's row. Writes stay behind the w24 approval gate.
6. **AWS vs Azure.** AWS: per-agent IAM role, AgentCore Gateway / Policy, Lake Formation read scope, CloudTrail. Azure: Entra managed identity, APIM policy, Azure RBAC, Application Insights — assembled. Azure RBAC-for-agents stays an open question.
7. **Right-size over time.** Track unused and denied access. A role that is too tight is as broken as one that is too broad — it just fails differently. Next: w30 — agent identity.
