# LinkedIn — w28

## Post A — Pattern

**Hook:** If your prompt injection defense lives in the system prompt, it doesn't. Injection rewrites the instructions the model already trusts.

**Body:**

- A guardrail written in a prompt is a suggestion, not a control. Injection rewrites the very rules meant to prevent it.
- Defense has to be structural: sanitize untrusted input at ingress, then gate every tool call at egress.
- Ingress sanitization of the customer email is one channel of several — apply it uniformly to retrieved docs, tool outputs, and peer-agent messages.
- Egress gating enforces intent: each proposed action is validated against user intent and logged before it runs.
- Treat detection as probabilistic. Let least privilege contain what gets through — never a prompt-based rule.

**Diagram:** the diagram.mmd boundary diagram is attached.

**CTA:** full lesson on the blog (link in the first comment).

---

## Post B — Opinion

**Thesis:** You do not secure agents with better prompts. You secure them with infrastructure outside the model.

**Body:**

- **AWS:** guardrails as managed proactive controls in CloudFormation/CDK; per-agent IAM workload identity; the Istanbul Bridge Pattern as a PII firewall at the edge.
- **Azure:** Foundry Agent Service, APIM at the boundary, Entra managed identity per agent, Application Insights for audit — assembled rather than one console. The "Prompt Shields" comparison stays an open question.
- **Discussion:** if you had to name one enforcing layer for every tool call, what would it be — and why that one?

**First comment:** link to the blog post.

---

## Comment starters

1. Where have you seen a prompt-based guardrail fail in production?
2. Is inline egress gating feasible without blowing the latency budget?
3. Should agent security live in IAM, or in the AI stack?
