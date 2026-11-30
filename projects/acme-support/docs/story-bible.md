# Acme Manufacturing — story bible (fictional)

Use these beats in weekly blog **Context** sections. All customer data is synthetic.

## Company

**Acme Manufacturing** sells direct-to-consumer hardware (Widget Pro, spare motors, power cables). Launches are seasonal; post-holiday support volume spikes. Leadership wants AI assistance without skipping architecture basics.

## Cast

| Name | Role | Story function |
|------|------|----------------|
| **Priya Sharma** | Head of customer support | Owns policy adherence and escalation SLAs |
| **Marcus Chen** | Platform engineer | Owns the support agent codebase and tags `stage-wNN` |
| **Jordan Lee** | Customer | Recurring example: Widget Pro motor failure, warranty replacement |
| **Sam Ortiz** | Tier-2 human agent | Receives handoffs with full context |

## Narrative arc

- **Q1 (w01–w13):** One trustworthy agent — retrieve, chain, route, ReAct, then plan, tools, MCP, agentic RAG, memory. Release **v1** at w13.
- **w14:** Retrospective — simulate **10× returns** after Black Friday; publish bottlenecks.
- **Q2 (w15–w26):** Multi-agent desk — supervisor, specialists, blackboard, events, sagas, human approval, KG-RAG. Release **v2** at w26.

## Recurring incidents (pin to weeks)

| Week | Incident |
|------|----------|
| w08 | Jordan’s motor failed under warranty; replacement needs warranty check → inventory → shipment **in order** |
| w09 | Finance wants refunds over $500 on a **workflow**; lookups stay agentic |
| w10 | Model tried to call `delete_order`; schema + allowlist block it |
| w11 | Marcus registers order/policy/ticket tools in one MCP-style registry |
| w12 | Agent searches only when thread lacks policy text |
| w13 | Returning customer; thread summary avoids re-asking order number |
| w22 | Refund succeeded but warehouse out of stock — saga must compensate |
| w24 | $2,400 refund needs manager approval before execution |