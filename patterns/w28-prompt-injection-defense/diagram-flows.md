# Diagram flows — w28

Named flows for the Acme support boundary. Walk each box in `diagram.mmd` in the blog **Architecture** section.

| Flow | Behavior |
|------|----------|
| Happy path | Untrusted input is sanitized at ingress, intent is extracted, the agent proposes an in-scope tool call, the gate approves it, the tool runs under least privilege, and the verdict is logged. |
| Injected instruction in an email | The W28 stage: the email is sanitized and tokenized before the agent reads it, so instruction-shaped content never reaches the model. |
| Injected instruction in a retrieved document | The payload bypasses the email sanitizer because it entered through retrieval; the model proposes an out-of-scope call and the intent gate blocks it. |
| Out-of-scope tool call blocked | The agent proposes a call that does not match user intent; the gate denies it before execution and the audit log records the denial. |
| Audit verdict | Every proposed call is logged with its verdict (allow or block), so a trace shows which step failed rather than only whether the final answer was good. |
| Acme stage | Sanitize the customer email before the agent reads it — closing one ingress while the other ingresses stay enumerated. |
