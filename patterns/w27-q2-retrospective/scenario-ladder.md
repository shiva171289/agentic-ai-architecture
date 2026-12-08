# Scenario ladder — w27 q2-retrospective

List variants for the retrospective family. Implement **only** this week's row;
link to future weeks for the rest.

| Variant | When you need it | This week | Ships |
|---------|------------------|-----------|-------|
| Single-agent retro (w14) | One trustworthy agent; measure before widening permissions | No | w14 |
| Fleet failure-mode catalogue + design challenge | Multi-agent desk at 3× agents and 3× volume; catalogue the seams before Q3 | **Yes** | w27 |
| Per-step eval at fleet scale | You must blame a box, not the final answer | No | w28+ |
| Fleet cost governance | Per-agent cost, SLOs, and burn-rate alerting | No | w34–w38 |
| Fleet identity + quarantine | Verifiable identity per agent, one-click quarantine of a rogue agent | No | w28+ |

## Open questions

- Where does the Acme handoff contract live? The corpus advises typed messages (w20) but names no canonical schema.
- What does a multi-agent golden set look like — sample size, sampling rate, pass threshold?
- Which failure mode do you induce first in a game day?
- Do per-agent cost/SLO signals catch quality regressions, or only spend?

## Reference

- Topic ladder: [content/topics/](../../content/topics/README.md)
- Acme stage: [07-running-use-case.md](../../docs/roadmap/07-running-use-case.md)
- Diagram: [diagram.mmd](diagram.mmd) · Flows: [diagram-flows.md](diagram-flows.md)
