# Scenario ladder — w31 mcp-gateways

List variants for the MCP-gateway family. Implement **only** this week's row; link to future weeks for the rest.

| Variant | When you need it | This week | Ships |
|---------|------------------|-----------|-------|
| Direct agent-to-server connections (no gateway) | Never for governance — the permission model lives in N×M agent/server pairs and a shadow server has no boundary | No | anti-pattern |
| Classic API gateway only (quotas, caching, managed endpoints) | You only need request-volume control and managed MCP endpoints, not per-tool, per-caller policy | No | anti-pattern |
| Per-agent policy enforced in the caller | Never — the decision sits inside the component under attack and is bypassable by construction | No | anti-pattern |
| **One MCP gateway fronting many servers, agent stays a caller** | Agents and people call a resource that must attribute each call and apply per-tool policy at one boundary | **Yes** | w31 |
| Unattended-agent credential via client-credentials exchange | The caller is an unattended agent and a static tool key in agent config is unacceptable | Partial (unattended path in the sample) | w31 |
| Vendor-native gateway inside one runtime's control plane | You accept single-runtime integration and a portability trade-off | Partial (single-cloud path in the adapter) | w31 |
| Gateway plus a service mesh (L4 mTLS + L7 tool policy) | You need network reachability and mutual transport auth as well as tool-level policy | No | (mesh + w31 boundary) |
| Offline evaluations of the gateway policy | A golden set for the allow/deny and audit claims | No | w32 |
| Online evaluations | Production regression sampling on gateway denials and audit attribution | No | w33 |
| OTel tracing of gateway decisions | Trace supervisor → gateway → tools, carrying the gateway decision as the span root | No | w34 |
| Model routing and token-aware quotas | Route and quota model access at the same boundary | No | w35 |
| Reliability and fallbacks | Degraded mode when the gateway is unavailable | No | w36 |

## Open questions

- **No throughput, latency, or SLO numbers for a central gateway.** The corpus gives adoption (~6,500 people and a growing number of AI agents, #37) but no request rate, added latency, or failure-mode data for the single-entry design — do not invent numbers.
- **How is per-tool authorization actually expressed at the gateway?** #132 names "Layer 7 tool-level policies" and #37 names "every action attributable to a named identity", but the corpus does not show the policy form that maps a principal to a tool. Whether that is IAM, a gateway rule set, or a policy document (cf. #85 Dogwood) is **Open question**.
- **Is there a corpus-backed way to discover and close shadow MCP servers?** #181 names the exposure and the need for "continuous vetting … of skills, plugins, MCP servers" but describes no discovery mechanism. **Open question.**
- **The MCP protocol side is under-cited.** The `mcp-blog` source produced no in-window entry and no `modelcontextprotocol.io` URL is corpus-backed, so the gateway's protocol semantics (transports, auth binding, capability negotiation) are **Open question** until a same-session spec fetch.
- **Preview vs GA for the named gateways.** #151 is Public Beta; #132 has pieces "in preview" and "in gated preview." Treat each product's maturity per its own post.

## Reference

- Topic ladder: [content/topics/](../../content/topics/README.md)
- Acme stage: [07-running-use-case.md](../../docs/roadmap/07-running-use-case.md)
- Diagram: [diagram.mmd](diagram.mmd) · Flows: [diagram-flows.md](diagram-flows.md)
