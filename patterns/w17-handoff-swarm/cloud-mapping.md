# Cloud mapping — w17

**Focus:** Session handoff

## AWS (sketch)

Handoff payload to Amazon Connect / custom tier-2 API with trace S3 URI.

Typical building blocks: Amazon Bedrock (models), AWS Lambda (tools), AWS Step Functions (deterministic segments), Amazon DynamoDB (state), Amazon EventBridge (events), CloudWatch and X-Ray (observability). **Verify current service names and limits in AWS documentation.**

## Azure (sketch)

Handoff to Dynamics / custom API with Application Insights correlation.

Typical building blocks: Microsoft Foundry (models and agents), Azure Functions (tools), Durable Functions (orchestration), Azure Cosmos DB (state), Azure Event Grid (events), Application Insights (observability). **Verify current service names and limits in Microsoft Learn.**

## Mapping discipline

- Keep the deterministic spine in the workflow engine; keep generative steps at the edges.
- One identity per tool handler; no shared admin keys on agent hosts.
- Export traces that include week id `w17` for cost allocation in mock drills.
