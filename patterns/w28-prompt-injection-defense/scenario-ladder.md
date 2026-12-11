# Scenario ladder — w28 prompt-injection-defense

List variants for the prompt-injection family. Implement **only** this week's row; link to future weeks for the rest.

| Variant | When you need it | This week | Ships |
|---------|------------------|-----------|-------|
| System-prompt guardrail | A category error: a guardrail inside the model's own context is bypassable by construction | No | anti-pattern |
| Static keyword blocklist | A cheap first filter for low-risk text | No | superseded |
| **Boundary sanitize + intent gate** | Untrusted ingress and a real enforcing layer to point at (gateway, IAM policy, sandbox egress rule) | **Yes** | w28 |
| Least-privilege tools | Bound the blast radius after the gate | No | w29 |
| Agent identity | Per-agent verifiable identity and audit actor | No | w30 |
| MCP gateway | Central tool gateway and policy enforcement | No | w31 |
| Offline evals | Golden injection set for the gate | No | w32 |
| Online evals | Production regression sampling and a logged verdict per call | No | w33 |
| OTel tracing | Trace supervisor → tools, including gate verdicts | No | w34 |
| Reliability and fallbacks | Circuit breaker and degraded mode when the gate is unavailable | No | w36 |

## Open questions

- What is "user intent" concretely — the original turn, a signed task spec, or a policy document? The corpus does not define the intent source, so "validates against user intent" is not yet reproducible.
- Where is the Azure "Prompt Shields" claim? Neither "Prompt Shields", "Model Armor", nor "Azure AI Content Safety" appears in this corpus window. Treat the Azure comparison as an open question.
- No production false-positive rate for semantic tool-call gating is published, and "high task utility" is undefined.
- What is the latency and cost of gating every call inline? Sources claim zero added latency and publish no numbers.

## Reference

- Topic ladder: [content/topics/](../../content/topics/README.md)
- Acme stage: [07-running-use-case.md](../../docs/roadmap/07-running-use-case.md)
- Diagram: [diagram.mmd](diagram.mmd) · Flows: [diagram-flows.md](diagram-flows.md)
