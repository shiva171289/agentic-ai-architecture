# LinkedIn — w31 mcp-gateways

## Post A — Pattern

**Hook:** If your AI agent talks directly to every tool, you have already lost the security argument. The permission model now lives in N×M places — every agent's config and every server's own check.

**Body:**

- Front every MCP server with **one identity-aware gateway**. Enforce identity, per-tool policy, and audit at the boundary. The agent stays a caller, not a policy engine.
- The decision — which agent, which tool, on whose behalf — lives at the gateway, **outside the agent's code**. Move it into the caller and you have made it bypassable by construction.
- Policy applies at **(caller, tool)** granularity. A classic API gateway governs request volume; this governs the tool and the caller.
- AWS: one identity-aware gateway on Amazon Bedrock AgentCore, tool-level policy decided outside the agent, OAuth 2.0 client credentials for unattended agents, CloudTrail for audit. Flagship case: ~6,500 people and a growing number of agents, every action attributable to a named identity.
- Azure: assemble APIM (managed MCP endpoints) + Entra managed identity + Application Insights. No named Azure MCP gateway in this window — verify before committing.
- The gateway must be the **only path**. A direct endpoint left open is a shadow server: well-governed traffic beside an ungoverned one.

**Diagram:** architecture diagram attached (exported from `diagram.mmd`); carousel slide list in the repo.

**CTA:** full lesson on the blog (link in the first comment).

---

## Post B — Opinion

**Thesis:** A gateway you can route around is not a boundary — it is decoration.

**Body:**

- **AWS** enforces per-tool policy at the platform level on AgentCore, so there are fewer places to get it wrong. **Azure** depends on assembling APIM, Entra, and logging correctly — configuration risk scales with the build. Both are a real single point of failure (SPOF) and a new latency hop on every call.
- The catch: it governs only the traffic that goes through it. If a hundred servers stay directly reachable, you have bought a governed bypass, not a boundary.
- And identity proves *who* called, not whether *what they did* was safe. The gateway bounds reach; it does not authorize business impact.

**Discussion:** How many of your agents' tools are reachable without going through the gateway — and who audited that list recently?

**First comment:** link to the blog post.

---

## Comment starters

1. We tried gateway enforcement but hit latency on the per-call authorization hop — how are you benchmarking that trade-off?
2. Where do developers bypass the gateway during prototyping, and how do you close that path without slowing delivery?
3. Who owns the per-tool policy once the fleet grows — platform or the tool teams?
