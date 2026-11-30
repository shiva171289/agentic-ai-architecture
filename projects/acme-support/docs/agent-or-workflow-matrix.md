# Agent or workflow — Acme decision matrix (w09)

Use this before defaulting to an agent.

| Signal | Prefer workflow | Prefer agent |
|--------|-----------------|--------------|
| Step count | Fixed, &lt; 6, known upfront | Variable; depends on observations |
| Branching | Deterministic rules | Model chooses among tools |
| Human approval | Required on every path | Only on exceptions |
| Cost SLA | Hard cap per ticket | Budget band with stop rule |
| Audit | Replay exact code path | Trace trajectory + tool calls |

## Acme examples

| Flow | Choice | Why |
|------|--------|-----|
| Refund &gt; $500 | Workflow + HITL (w24) | Compliance; predictable |
| Order status lookup | Agent (w07 ReAct) | May skip tool when facts present |
| Replacement parts | Plan-and-execute (w08) | Plan approved before writes |
| Ticket triage | Lightweight agent | One read tool |

**Rejected:** Single mega-agent for refunds — unpredictable cost and weak audit.