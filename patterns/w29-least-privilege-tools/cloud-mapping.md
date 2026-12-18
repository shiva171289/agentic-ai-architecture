# Cloud mapping — Least-privilege tools (w29)

**Focus:** Scoped IAM / RBAC. This week maps how each cloud **enforces** least privilege for agent tool use — a per-role identity, a decision point outside the model, and read/write scoping in the layer that owns the resource.

## Cloud-agnostic core

Least-privilege tools needs six cloud-agnostic capabilities. They hold on any platform:

1. **A per-role identity** — each agent runs as its own principal, not a shared execution role.
2. **A policy decision point outside the model** — something that authorizes a proposed call before it runs.
3. **Resource-layer enforcement** — the data store, gateway, or network rule applies the caller's scope.
4. **Scoped reads** — the query runs under the caller's role, so a broad grant cannot return every tenant's row.
5. **Short-lived, revocable credentials** — scope includes duration, not only breadth.
6. **An audit verdict per call** — a logged allow/deny decision attributable to the caller.

The pattern logic (scope the role, authorize the call, log the verdict) is identical on both clouds. Only the service names change, and the **enforcing layer** is what makes it a control rather than a suggestion.

## AWS

| Component | Service | Notes |
|-----------|---------|-------|
| Per-agent identity | AWS IAM role per agent | One scoped role per specialist, not a shared execution role (#104) |
| Decision point / enforcement | Bedrock AgentCore Gateway / AgentCore Policy | Authorize the proposed call before it executes (#244) |
| Resource-layer access | Amazon Lake Formation, RDS IAM auth | Reads run under the caller's role; table/column-level access (#143, #103) |
| Scoped reads | Lake Formation row/column predicates | Per-user identity, not a shared service identity (#143) |
| Short-lived credentials | IAM Cross Organization Delegation and Access | Time-bound, revocable grants recorded in CloudTrail (#76, #16) |
| Loop bounds | Application-owned breaker + AgentCore Policy | Circuit breaker, session budget cap, bounded retries at the call site (#102) |
| Guardrail / policy effects | Bedrock Guardrails in AgentCore Policy | Output redaction, suppress, interrupt on tool outputs (#138) |
| Audit | CloudWatch Logs + CloudTrail | Caller, role, and decision per call (#76) |
| Network segmentation | AWS Transit Gateway Policy-Based Routing | Separate routing domains to limit lateral movement (#203) |
| Right-sizing | IAM unused-access analyzer | Report unused permissions; scope roles down toward least privilege (#251) |
| Supply chain | Verifiable, OCI-packaged skills | Approving a skill grants what it can read and run (#129) |

### AWS diagram notes

API Gateway → each agent under its own IAM role → agent runtime → proposed tool call → AgentCore Gateway / AgentCore Policy decides → tool → data layer enforces the caller's role (Lake Formation) → CloudWatch Logs and CloudTrail record the verdict. The unused-access analyzer feeds the right-sizing loop. **Verify current service names and limits in AWS documentation.**

## Azure

| Component | Service | Notes |
|-----------|---------|-------|
| Per-agent identity | Microsoft Entra ID managed identity | One identity per agent; assembly, not a single console |
| Decision point / enforcement | APIM policy + Azure Policy | Authorize the proposed call at the boundary |
| Resource-layer access | Azure RBAC + (Microsoft Purview for data) | Role assignments scoped per tool |
| Scoped reads | Azure RBAC + APIM policy | Row/column scoping is assembled; verify in Microsoft Learn |
| Short-lived credentials | Azure Key Vault + Entra token service | OAuth2/OIDC tokens with a bounded lifetime |
| Loop bounds | APIM policy + application code | Rate limits, quotas, bounded retries |
| Guardrail / policy effects | APIM policy / Foundry content filters | Bound model inputs and outputs |
| Audit | Azure Application Insights + Entra sign-in logs | Caller, role, and decision per call |
| Network segmentation | Azure Firewall / NSGs | Isolate agent workloads |
| Right-sizing | Entra access reviews + Azure Advisor | Review unused role assignments, tighten |
| Supply chain | **Open** — no corpus entry for an Azure agent-skill distribution model | Treat as an open question |

### Azure diagram notes

API Management at the boundary → each agent under an Entra managed identity with scoped RBAC → Microsoft Foundry Agent Service → proposed tool call → APIM policy / Azure Policy decides → tool → data layer enforces the caller's role via Azure RBAC → Application Insights records the verdict. **Verify current service names in Microsoft Learn.**

## Comparison

| Dimension | AWS | Azure |
|-----------|-----|-------|
| Managed agent runtime | Bedrock AgentCore Runtime (#244) | Microsoft Foundry Agent Service |
| Per-agent identity | IAM role per agent (#104) | Entra managed identity per agent |
| Policy enforcement layer | AgentCore Gateway / AgentCore Policy (#138) | APIM policy + Azure Policy |
| Data-layer read scoping | Lake Formation table/column access (#143, #103) | Azure RBAC + Purview (assembled) |
| Short-lived credentials | IAM Cross Organization Delegation (#76, #16) | Entra token service + Key Vault |
| Audit | CloudWatch Logs + CloudTrail (#76) | Application Insights + Entra logs |
| Right-sizing | IAM unused-access analyzer (#251) | Entra access reviews / Azure Advisor |
| Azure RBAC for agents | n/a | **Open** — no corpus entry this window |
| Typical lock-in | High (AgentCore, Guardrails, Lake Formation) | Medium (Entra, APIM, Foundry) |

## Indicative cost (1,000 runs)

Assumptions: about six model calls per multi-agent ticket, one authorization decision per proposed tool call, and one read per retrieved document. Mock mode is near-zero. Managed-cloud figures are order-of-magnitude only.

| Cloud | Est. USD | Note |
|-------|----------|------|
| AWS | Order of $5–25 | Dominated by model tokens plus a per-call authorization step; no published AgentCore price |
| Azure | Order of $5–25 | Same shape; watch cross-service cost reporting for the decision point |

Sources name the mechanisms but publish no cost or latency numbers. Treat both figures as unverified; budget for a per-call check and a review cadence until measured.

## Portability notes

- The contract — scope the role, authorize the call, log the verdict — is plain data and moves between clouds unchanged.
- The decision point is the most portable idea and the least portable implementation: the *concept* of authorizing a call before execution is universal, but the enforcing layer (AgentCore Gateway vs APIM policy) is cloud-specific.
- Data-layer read scoping (Lake Formation vs Azure RBAC/Purview) is the second least-portable layer.
- Loop bounds (circuit breaker, budget cap, bounded retries) are application-owned and portable in design.
- Keep the role model and the golden denial set cloud-agnostic so the same measurement runs on both deployments.

## Deprecated / rename flags

- **Do not cite an Azure RBAC-for-agents feature from this corpus window.** It has no Azure agent-RBAC entry; treat the Azure column as an assembly and verify in Microsoft Learn.
- AWS "AgentCore" naming is young and moves quickly; confirm the current module names (Runtime, Gateway, Policy, Observability) in AWS documentation.
- Microsoft Foundry Agent Service naming should be confirmed in Microsoft Learn.
- Every claim here is order-of-magnitude and dated **2026-12-18**.
