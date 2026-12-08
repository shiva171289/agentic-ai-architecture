# Q2 design challenge — 3× agents at 3× ticket volume

**Scenario:** Acme closes Q2 (Acme v2). The desk now runs a supervisor, specialist agents, a shared blackboard, timer-driven background cases, refund/reship sagas, a human-approval gate, and knowledge-graph retrieval. Next quarter it triples the agent fleet and the ticket volume in the same window.

**Challenge:** Design the failure-mode plan.

- **Which single metric per agent** would have caught the first production regression?
- **Where does the handoff contract live** — the thing a specialist returns to its supervisor?
- **Which one failure mode** would you induce on purpose in a game day before Q3?

## Failure-mode catalogue (Acme v2)

| Failure mode | What it looks like | First signal |
|--------------|--------------------|--------------|
| Unowned agents | An agent with no owner and no metric | Fleet registry has agents with a blank owner |
| Seam drift | Plausible-but-wrong specialist result; a resumed case validates a checkpoint against a moved schema | Handoff contract violations / checkpoint resume errors |
| Cost runaway | A loop spends tokens across thousands of runs | Per-agent cost and burn-rate SLO |
| Shared-state poisoning | One bad blackboard/KG write spreads to every reader | Retrieval precision and write lineage |
| Guardrail bypass | A hop skips a control because guardrails sit in agent code | Boundary policy denials |
| Silent quality drop | Mock drills pass; production exposes a missing branch | Canary prompt in offline eval |

## Marcus's reference answer

- **Metric per agent.** Pin one metric per box (see `core/quarter2_fleet.py`): routing error rate, policy violation rate, handoff latency p95, escalation precision, checkpoint resume errors, compensation rate, retrieval precision. A quality-only retrospective misses the cost and the seam.
- **Handoff contract.** Write one typed schema for "what a specialist returns to its supervisor" (w15–w16, w20) and version it; validate checkpoints against the schema (w19/w23) so a moved schema fails loudly.
- **Induce first.** Start with **seam drift** — it is the failure the shelved multi-agent reference (w26) cannot yet attribute to a box. Add per-step traces (w06/w26) before widening any permissions in Q3.

Publish your answer in the w27 retrospective threads.
