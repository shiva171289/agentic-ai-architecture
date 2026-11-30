# Cloud mapping — w09

**Focus:** Decision criteria

## AWS (sketch)

Decision matrix maps high-value refunds to Step Functions with human tasks; lookups stay on AgentCore runtime.

Typical building blocks: Amazon Bedrock (models), AWS Lambda (tools), AWS Step Functions (deterministic segments), Amazon DynamoDB (state), Amazon EventBridge (events), CloudWatch and X-Ray (observability). **Verify current service names and limits in AWS documentation.**

## Azure (sketch)

Logic Apps / Durable for deterministic refunds; Foundry agents for open-ended threads.

Typical building blocks: Microsoft Foundry (models and agents), Azure Functions (tools), Durable Functions (orchestration), Azure Cosmos DB (state), Azure Event Grid (events), Application Insights (observability). **Verify current service names and limits in Microsoft Learn.**

## Mapping discipline

- Keep the deterministic spine in the workflow engine; keep generative steps at the edges.
- One identity per tool handler; no shared admin keys on agent hosts.
- Export traces that include week id `w09` for cost allocation in mock drills.
