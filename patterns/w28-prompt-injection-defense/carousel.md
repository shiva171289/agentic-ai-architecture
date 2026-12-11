# Carousel — w28

1. **The problem on the Acme desk.** A hostile instruction can arrive inside ordinary content — a support email, a retrieved policy page, a tool result, another agent's message. A guardrail in the system prompt cannot stop it.
2. **The pattern.** Two layers: sanitize untrusted input at ingress, then gate every proposed tool call against intent at egress — enforced outside the model.
3. **Ingress sanitization.** At the boundary, detect and tokenize sensitive data and strip instruction-shaped content from the email, retrieved documents, tool outputs, and peer messages before the agent reads them.
4. **Egress intent gate.** Before any tool call runs, the gate checks the proposal against user intent and plain-language policy — at the gateway, not in the prompt — and logs a verdict.
5. **AWS vs Azure.** AWS: guardrails as managed proactive controls, per-agent IAM identity, the Istanbul Bridge Pattern as an edge PII firewall. Azure: Foundry Agent Service, APIM at the boundary, Entra managed identity, Application Insights — assembled, and the "Prompt Shields" comparison stays open.
6. **Try it + next lesson.** Sanitize the Acme customer email in `projects/acme-support/core/injection_defense.py`; measure the gate on an injection golden set. Next: w29 — least-privilege tools.
