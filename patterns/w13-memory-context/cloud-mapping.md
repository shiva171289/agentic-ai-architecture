# Cloud mapping — w13

**Focus:** AgentCore Memory vs Foundry threads

## AWS (sketch)

AgentCore Memory or DynamoDB thread summary + S3 transcript archive.

Typical building blocks: Amazon Bedrock (models), AWS Lambda (tools), AWS Step Functions (deterministic segments), Amazon DynamoDB (state), Amazon EventBridge (events), CloudWatch and X-Ray (observability). **Verify current service names and limits in AWS documentation.**

## Azure (sketch)

Foundry threads + Cosmos summary document with token budget trim.

Typical building blocks: Microsoft Foundry (models and agents), Azure Functions (tools), Durable Functions (orchestration), Azure Cosmos DB (state), Azure Event Grid (events), Application Insights (observability). **Verify current service names and limits in Microsoft Learn.**

## Mapping discipline

- Keep the deterministic spine in the workflow engine; keep generative steps at the edges.
- One identity per tool handler; no shared admin keys on agent hosts.
- Export traces that include week id `w13` for cost allocation in mock drills.
