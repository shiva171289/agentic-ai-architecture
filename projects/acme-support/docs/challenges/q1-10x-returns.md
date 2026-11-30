# Q1 design challenge — 10× returns volume

**Scenario:** Acme’s holiday campaign drives 10× return tickets for Widget Pro.

## Bottlenecks observed (mock drill)

1. ReAct loops multiply latency on order lookups — need caching (w35 later).
2. Plan approval queue is human-sized for one manager — need batch approve UI.
3. Memory summaries truncated aggressively — tune `max_messages`.

## Marcus’s answer

- Keep w08 plan-and-execute for replacement parts (auditable).
- Route bulk “where is my refund” to fast model path (w03).
- Defer multi-agent until w15 — supervisor handles fan-out.

Publish your answer in w14 retrospective threads.