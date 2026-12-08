# Cloud mapping — Q2 retrospective + design challenge (w27)

**Focus:** Quarter round-up. This week maps how each cloud **governs, observes, and costs a fleet** of agents — the services a retrospective measures against — rather than adding a new control-flow pattern.

## Cloud-agnostic core

A retrospective at 3× agents and 3× ticket volume needs four cloud-agnostic capabilities. They hold on any platform:

1. **A fleet inventory** — an enumerable list of every agent, its owner, and its tools. Without it you cannot attribute a failure to a box.
2. **Per-agent identity and per-step traces** — each agent's action is attributable before any post-mortem is useful.
3. **Per-agent cost and SLO signals** — cost compounds per step, so a runaway loop is a runaway bill.
4. **Guardrails at the boundary** — enforcement sits outside the agent's code so no hop can bypass it.

The pattern logic (fleet catalogue + metric-per-agent + induced-failure drill) is identical on both clouds. Only the service names change.

## AWS

| Component | Service | Notes |
|-----------|---------|-------|
| Model | Amazon Bedrock | Guardrails compose with third-party guardrail policies on AgentCore |
| Runtime | AgentCore Runtime | Supervisor and specialist agents; AgentCore Gateway for MCP tools |
| Fleet governance | AWS Agent Registry | Fleet view: one console per agent, risk signals, one-click quarantine, shadow-agent detection |
| Identity | AWS IAM agent/workload identity (preview) | Verifiable, SPIFFE-compliant identity per agent, attributable in CloudTrail |
| State | Amazon DynamoDB | Blackboard / case state; S3 for transcripts |
| Workflow | AWS Step Functions | Deterministic saga segments and the human-approval task |
| Events | Amazon EventBridge | `ticket.created` and timer-driven background cases |
| Observability | CloudWatch Omni, X-Ray | Per-agent cost visibility and SLOs with burn rates; lower-cost built-in evaluations |

### AWS diagram notes

Ingress (API Gateway) → AgentCore runtime (supervisor → specialists) → AgentCore Gateway (MCP tools). Shared state lives in DynamoDB; the refund/reship saga and the human-approval step run as Step Functions workflows; events flow on EventBridge. CloudWatch Omni and X-Ray carry per-agent traces, and AWS Agent Registry holds the fleet view that the retrospective reads. The Agent Tokenomics Framework is the cost-governance lens for the quarter. **Verify current service names and limits in AWS documentation.**

## Azure

| Component | Service | Notes |
|-----------|---------|-------|
| Model | Microsoft Foundry (Azure OpenAI models) | Guardrails and content filters at the model boundary |
| Runtime | Microsoft Foundry Agent Service | Supervisor and specialist agents; Foundry Toolbox groups tools behind one endpoint |
| Fleet governance | Foundry agent catalog + Azure Policy | Inventory and policy-based quarantine of agent resources |
| Identity | Microsoft Entra managed identity | One identity per agent; role assignments scoped per tool |
| State | Azure Cosmos DB | Blackboard / case state; Blob Storage for transcripts |
| Workflow | Azure Durable Functions | Deterministic saga orchestration and the approval activity |
| Events | Azure Event Grid | Ticket events and timer triggers |
| Observability | Azure Application Insights | Per-agent traces, cost and SLO dashboards |

### Azure diagram notes

Ingress (APIM) → Foundry Agent Service (supervisor → specialists) → Foundry Toolbox (MCP-style tools). Cosmos DB holds shared state; Durable Functions run the saga and the human-approval activity; Event Grid carries ticket events. Application Insights is the observability spine for the fleet. **Verify current service names and limits in Microsoft Learn.**

## Comparison

| Dimension | AWS | Azure |
|-----------|-----|-------|
| Managed agent runtime | Bedrock AgentCore Runtime | Microsoft Foundry Agent Service |
| Fleet registry / quarantine | AWS Agent Registry fleet view (one-click quarantine, shadow-agent detection) | Foundry agent catalog + Azure Policy (no single documented fleet-quarantine flow) |
| Agent identity | IAM agent/workload identity, SPIFFE-compliant | Entra managed identity per agent |
| Per-agent cost visibility | AgentCore cost visibility + CloudWatch Omni | Application Insights + Foundry cost reporting, split across services |
| Guardrail enforcement point | AgentCore policy, outside the agent's code | Foundry guardrails / APIM policy at the boundary |
| Typical lock-in | Registry, Gateway, and Observability APIs are AgentCore-specific | Agent Service and Durable Functions bind the orchestration |

## Indicative cost (1,000 runs)

Assumptions: about 6 model calls per multi-agent ticket (supervisor + specialist + eval), a short shared-memory read/write per case, and one retrieval. Mock mode is near-zero. Managed-cloud figures are order-of-magnitude only.

| Cloud | Est. USD | Note |
|-------|----------|------|
| AWS | Order of $5–25 | Dominated by model tokens; add per-agent cost attribution, not a new serial step |
| Azure | Order of $5–25 | Same shape; watch cross-service cost reporting |

A retrospective week adds facilitator effort, not runtime steps: it does not increase cost per run versus w26. The design challenge changes no serial path.

## Portability notes

- The fleet catalogue and the metric-per-agent decision are plain data; they move between clouds unchanged.
- Identity is the least portable layer: SPIFFE-style workload identity (AWS) and Entra managed identity (Azure) differ in issuance and audit surface.
- Fleet-quarantine is the biggest feature gap: AWS Agent Registry publishes a one-click quarantine and shadow-agent detection; on Azure the equivalent is a policy set you assemble yourself.
- Keep the deterministic spine (saga, approval) in the workflow engine on both clouds so the retrospective measures the same seams on each.

## Deprecated / rename flags

- AWS "AgentCore" naming is young and moves quickly; confirm the current module names (Runtime, Gateway, Observability, Registry) in AWS documentation before production.
- Azure AI Foundry was renamed from "Azure AI Studio"; confirm current names in Microsoft Learn.
- Do not cite a feature as production-ready from this mapping alone — every claim here is order-of-magnitude and dated **2026-12-08**.
