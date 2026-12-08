# Carousel — w27

1. **The problem on the Acme desk.** Acme v2 runs a multi-agent support fleet. At 3× agents and 3× ticket volume, the failures are at the seams — stale shared state, misread handoffs, silent cost growth.
2. **The pattern.** Q2 retrospective + design challenge. Not a new control-flow pattern: a failure-mode catalogue and a published challenge before Q3 hardening.
3. **Failure-mode catalogue.** Unowned agents · seam drift · cost runaway · shared-state poisoning · guardrail bypass between hops · silent quality drop.
4. **The metric-per-agent decision.** One metric per box: routing error rate, policy violation rate, handoff latency p95, escalation precision, checkpoint resume errors, compensation rate, retrieval precision.
5. **AWS vs Azure.** AWS: Agent Registry fleet view, AgentCore runtime and gateway, per-agent cost visibility, workload identity. Azure: Foundry Agent Service, APIM, Cosmos DB, Durable Functions, Application Insights.
6. **Try it + next lesson.** Catalogue your fleet in `projects/acme-support/core/quarter2_fleet.py`; induce one seam failure in a game day. Next: w28 — prompt injection defense.
