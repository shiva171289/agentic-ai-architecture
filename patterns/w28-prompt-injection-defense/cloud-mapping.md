# Cloud mapping — Prompt injection defense (w28)

**Focus:** Guardrails vs Prompt Shields. This week maps where each cloud **enforces a boundary control** — the ingress sanitizer and the egress intent gate — rather than adding a new control-flow pattern.

## Cloud-agnostic core

Prompt injection defense needs four cloud-agnostic capabilities. They hold on any platform:

1. **An ingress sanitizer** — a boundary component that strips or tokenizes sensitive and instruction-shaped content before the model reads it.
2. **An intent source** — a definition of what the user actually asked for, captured outside the attacker-editable content.
3. **An egress gate** — a component that validates each proposed tool call against intent and policy *before* execution, at a point the model cannot rewrite.
4. **An audit verdict per call** — a logged allow/block decision for every gated call, attributable to a step.

The pattern logic (sanitize ingress + gate egress + log a verdict) is identical on both clouds. Only the service names change, and the *enforcing layer* is what makes it a control rather than a suggestion.

## AWS

| Component | Service | Notes |
|-----------|---------|-------|
| Model | Amazon Bedrock | Guardrails compose with third-party guardrail policies |
| Runtime | AgentCore Runtime | The agent runs here; AgentCore Gateway brokers MCP tools |
| Ingress sanitizer | AWS Lambda + an AWS Local Zone (Istanbul Bridge Pattern) | Detect and tokenize PII at the edge; send sanitized payloads over PrivateLink (#202) |
| Egress gate | AgentCore Gateway / gateway policy | Validate the proposed tool call before it executes |
| Identity | AWS IAM agent/workload identity (preview) | One verifiable identity per agent; attributable in CloudTrail (#222) |
| Guardrails as code | AWS CloudFormation and CDK | 88 managed proactive controls that run before resource changes (#77) |
| Audit | CloudWatch Logs + CloudTrail | Store the plan, tool args, and gate verdict per call |

### AWS diagram notes

Ingress (API Gateway) → sanitizer (Lambda or a Local Zone PII firewall) → AgentCore Runtime (the agent) → proposed tool call → AgentCore Gateway intent gate → MCP tools → CloudWatch Logs and CloudTrail for the verdict. Per-agent IAM workload identity applies on every hop, and guardrails are expressed as managed proactive controls in CloudFormation/CDK. **Verify current service names and limits in AWS documentation.**

## Azure

| Component | Service | Notes |
|-----------|---------|-------|
| Model | Microsoft Foundry (Azure OpenAI models) | Guardrails and content filters at the model boundary |
| Runtime | Microsoft Foundry Agent Service | The agent runs here; Foundry Toolbox groups tools behind one endpoint |
| Ingress sanitizer | APIM policy / Foundry content filters | Strip or tokenize untrusted input at the boundary |
| Egress gate | APIM policy / Foundry guardrail | Validate the proposed tool call before execution |
| Identity | Microsoft Entra managed identity | One identity per agent; role assignments scoped per tool |
| Audit | Azure Application Insights | Per-call verdict, traces, and cost dashboards |

### Azure diagram notes

Ingress (APIM) → sanitizer (APIM policy or Foundry content filter) → Foundry Agent Service → proposed tool call → intent gate (APIM policy or Foundry guardrail) → Foundry Toolbox tools → Application Insights for the verdict. Entra managed identity is applied per agent. **Verify current service names in Microsoft Learn.**

## Comparison

| Dimension | AWS | Azure |
|-----------|-----|-------|
| Managed agent runtime | Bedrock AgentCore Runtime | Microsoft Foundry Agent Service |
| Ingress sanitizer | Lambda + Local Zone PII firewall (Istanbul Bridge Pattern) | APIM policy / Foundry content filter |
| Egress gate | AgentCore Gateway policy, outside the agent's code | APIM policy / Foundry guardrail at the boundary |
| Agent identity | IAM agent/workload identity (preview) | Entra managed identity per agent |
| Guardrails as code | 88 managed proactive controls in CloudFormation/CDK | Azure Policy + APIM policy (assembled) |
| Prompt-attack detection ("Prompt Shields") | **Open** — no corpus entry for Bedrock Guardrails prompt-attack detection | **Open** — "Prompt Shields"/"Model Armor" absent from this corpus window |
| Typical lock-in | Gateway, Registry, and Observability APIs are AgentCore-specific | Agent Service and APIM bind the boundary |

## Indicative cost (1,000 runs)

Assumptions: about 6 model calls per multi-agent ticket, one sanitizer pass on the email plus each retrieved document, and one gate evaluation per proposed tool call. Mock mode is near-zero. Managed-cloud figures are order-of-magnitude only.

| Cloud | Est. USD | Note |
|-------|----------|------|
| AWS | Order of $5–25 | Dominated by model tokens; the sanitizer and gate add a step — measure per-step |
| Azure | Order of $5–25 | Same shape; watch cross-service cost reporting for the gate |

## Portability notes

- The boundary contract — sanitize ingress, gate egress, log a verdict — is plain data and moves between clouds unchanged.
- The sanitizer is the least portable layer: the Local Zone PII-firewall pattern (AWS) and the APIM-policy sanitizer (Azure) differ in where tokenization happens.
- The gate is the most portable idea and the least portable implementation: the *concept* of validating a call before execution is universal, but the enforcing layer (AgentCore Gateway vs APIM policy) is cloud-specific.
- Keep the intent source and the golden set cloud-agnostic so the same attack corpus measures both deployments.

## Deprecated / rename flags

- AWS "AgentCore" naming is young and moves quickly; confirm the current module names (Runtime, Gateway, Observability, Registry) in AWS documentation.
- Azure AI Foundry was renamed from "Azure AI Studio"; confirm current names in Microsoft Learn.
- **Do not cite an Azure "Prompt Shields" or "Model Armor" feature from this mapping.** Neither appears in the 2026-12-04 → 2026-12-11 corpus window; both are open questions.
- Every claim here is order-of-magnitude and dated **2026-12-11**.
