# Cloud mapping — w08

**Focus:** Long-running planners

## AWS (sketch)

Bedrock AgentCore or Agents Classic orchestration with Step Functions for fixed post-plan steps; store approved plan in DynamoDB before tool Lambdas run.

Typical building blocks: Amazon Bedrock (models), AWS Lambda (tools), AWS Step Functions (deterministic segments), Amazon DynamoDB (state), Amazon EventBridge (events), CloudWatch and X-Ray (observability). **Verify current service names and limits in AWS documentation.**

## Azure (sketch)

Foundry Agent Service plus Durable Functions orchestrator; plan artifact in orchestrator state; Activity Functions execute each checklist step.

Typical building blocks: Microsoft Foundry (models and agents), Azure Functions (tools), Durable Functions (orchestration), Azure Cosmos DB (state), Azure Event Grid (events), Application Insights (observability). **Verify current service names and limits in Microsoft Learn.**

## Mapping discipline

- Keep the deterministic spine in the workflow engine; keep generative steps at the edges.
- One identity per tool handler; no shared admin keys on agent hosts.
- Export traces that include week id `w08` for cost allocation in mock drills.
