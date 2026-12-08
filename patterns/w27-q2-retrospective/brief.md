# Brief — w27 q2-retrospective

**Topic:** Q2 retrospective + design challenge — multi-agent failure modes at scale
**Date researched:** 2026-12-08
**Corpus:** `content/source-corpus/latest.md` (303 entries, window 7 days, generated 2026-12-08)
**Pattern:** Q2 retrospective + design challenge
**Level:** Practitioner
**Mapping focus:** Quarter round-up
**Acme stage (W27):** Retire the v2 doubts — catalogue the multi-agent failure modes at scale and publish the design challenge

## Summary

Acme closes Q2 (Acme v2): the multi-agent desk now runs a supervisor, specialist agents, a shared blackboard, timer-driven background cases, refund/reship sagas, a human-approval gate, and knowledge-graph RAG. This week is a buffer week, so the deliverable is not a new control-flow pattern — it is the retrospective artefact plus a design challenge: *"Acme now runs 3× the agents at 3× the ticket volume; what breaks first, and how would you see it break?"* The corpus this month is unusually well aligned with that question. The major clouds' newest releases are about governing, observing, and costing a **fleet** of agents — not adding another one: AWS Agent Registry gained a fleet view with one-click quarantine and shadow-agent detection; AgentCore Observability added per-agent cost visibility and cut built-in-evaluator pricing; Google Cloud published an AgentOps/CICD blueprint that registers agents for multi-agent discovery; and AWS published an "agentic OS" that coordinates isolated workers over an append-only event log. Read the corpus as a list of failure modes that vendors have already met in production: unowned agents, per-step cost runaway, cross-agent state drift, and guardrail bypass between hops. The honest caution is also in the sources — Telia reports that fewer than half of enterprise AI pilots reach production at all, and the wins come from *team-owned* agents behind a shared orchestration layer with identity verified at every hop and a human on every write, not from agent count.

## Sources

Corpus entries (vendor blogs from `content/source-corpus/latest.md`, window 2026-12-01 → 2026-12-08):

| Title | URL | Date accessed |
|-------|-----|---------------|
| AWS — How Telia scales team-owned AI agents on Amazon Bedrock AgentCore | https://aws.amazon.com/blogs/machine-learning/how-telia-scales-team-owned-ai-agents-on-amazon-bedrock-agentcore/ | 2026-12-08 |
| AWS — Cross-agent semantic memory with Amazon Bedrock AgentCore | https://aws.amazon.com/blogs/machine-learning/cross-agent-semantic-memory-with-amazon-bedrock-agentcore/ | 2026-12-08 |
| AWS — Introducing Agent Tokenomics Framework: govern and optimize agentic AI costs on Amazon Bedrock AgentCore | https://aws.amazon.com/blogs/opensource/introducing-agent-tokenomics-framework-govern-and-optimize-agentic-ai-costs-on-amazon-bedrock-agentcore/ | 2026-12-08 |
| AWS — Enforce content safety with guardrails with Policy in Amazon Bedrock AgentCore | https://aws.amazon.com/blogs/machine-learning/enforce-content-safety-with-guardrails-with-policy-in-amazon-bedrock-agentcore/ | 2026-12-08 |
| AWS — Deflection is dead. The handoff is next: Introducing Resolutions in Connect Customer | https://aws.amazon.com/blogs/contact-center/deflection-is-dead-the-handoff-is-next/ | 2026-12-08 |
| AWS — Orchestrate back-office work with Resolutions on Amazon Connect Customer | https://aws.amazon.com/blogs/contact-center/orchestrate-back-office-work-with-resolutions-on-amazon-connect-customer/ | 2026-12-08 |
| AWS — Reduce Amazon EMR and Amazon MWAA debugging time with custom agent skills | https://aws.amazon.com/blogs/big-data/reduce-amazon-emr-and-amazon-mwaa-debugging-time-with-custom-agent-skills/ | 2026-12-08 |
| AWS — Agentic OS: How AWS Quick runs and coordinates agents | https://aws.amazon.com/blogs/machine-learning/agentic-os-how-aws-quick-runs-and-coordinates-agents/ | 2026-12-08 |
| AWS — Amazon Bedrock AgentCore now brings third-party guardrails to AgentCore policy | https://aws.amazon.com/about-aws/whats-new/2026/12/agentcore-policy-3-p-guardrails/ | 2026-12-08 |
| AWS — Amazon Bedrock AgentCore adds cost visibility for every agent and fleet, plus lower-cost evaluations | https://aws.amazon.com/about-aws/whats-new/2026/12/agentcore-agent-fleet-cost-visibility/ | 2026-12-08 |
| AWS — AWS Agent Registry now includes fleet view for centralized agent governance | https://aws.amazon.com/about-aws/whats-new/2026/12/aws-agent-registry-fleet-view-governance/ | 2026-12-08 |
| AWS — AWS IAM announces support for agent and workload identity (preview) | https://aws.amazon.com/about-aws/whats-new/2026/12/aws-iam-agent-workload-identity/ | 2026-12-08 |
| AWS — Amazon CloudWatch Omni now includes agent experiments, agent cost, and SLOs | https://aws.amazon.com/about-aws/whats-new/2026/12/cloudwatch-omni-agent-observability-v2/ | 2026-12-08 |
| Google Cloud — Automating CI/CD and AgentOps for BigQuery data agents | https://cloud.google.com/blog/products/data-analytics/how-to-build-cicd-pipelines-for-bigquery-data-agents/ | 2026-12-08 |
| Google Cloud — Built for enterprise reliability: Inside Google's self-healing global network for the AI era | https://cloud.google.com/blog/products/networking/inside-googles-self-healing-global-network-for-the-ai-era/ | 2026-12-08 |
| Google Cloud — Add a knowledge and context layer to Gemini with the Neo4j Agent | https://cloud.google.com/blog/products/ai-machine-learning/add-knowledge-graphs-to-your-context-layer-in-gemini-with-the-neo4j-agent/ | 2026-12-08 |
| LangChain — Fine-tuning an open model on our docs agent's traces | https://www.langchain.com/blog/fine-tuning-an-open-model-on-our-docs-agents-traces | 2026-12-08 |
| LangChain — Evaluating OpenWiki with WikiBench | https://www.langchain.com/blog/evaluating-openwiki-with-wikibench | 2026-12-08 |

Primary sources fetched this session (doc roots and reference material for the design challenge):

| Title | URL | Date accessed |
|-------|-----|---------------|
| AWS — Amazon Bedrock AgentCore docs (doc root) | https://docs.aws.amazon.com/bedrock/ | 2026-12-08 |
| Microsoft — Azure AI Foundry docs (doc root) | https://learn.microsoft.com/en-us/azure/ai-foundry/ | 2026-12-08 |
| Anthropic — An Update On Independent Evaluators (corpus index entry; verify body on the live URL) | https://www.anthropic.com/news/an-update-on-independent-evaluators | 2026-12-08 |

Corpus notes for the reviewer:

- No corpus entry names the pattern "Q2 retrospective" or "design challenge" — this is a buffer-week artefact. Vendor claims below map to the entries in the table above.
- The Anthropic evaluator entry appears in the corpus as an **index entry only** ("open URL for full text; do not invent body content"). Do not attribute body claims to it.
- The doc-root rows are cited as doc roots, not as vendor-blog claims.
- **NIST AI RMF** is referenced by name only (as in the w26 ADR), not fetched this session; its URL is outside `allowed_link_hosts`, so no URL is cited for it.

## Key concepts

- **Failure moves to the seams as agent count grows.** Almost every production failure in a multi-agent desk is a *handoff* failure, not a model failure: a specialist returns a plausible-but-wrong result, the shared blackboard holds stale state, or a case resumes from a checkpoint against a schema that moved. AWS's own guidance for the new Contact "Resolutions" flow frames the market shift as "deflection is dead, the handoff is next" — the hard part is the work that continues after one agent stops.
- **Fleet governance is now a product, which tells you people were losing track of agents.** AWS Agent Registry's fleet view gives one console for every agent in an organisation, with risk signals, **one-click quarantine** (ends running sessions and blocks new ones), and detection of **shadow agents** — workloads that act like agents but were never registered. If you can't list your agents, you can't attribute a failure to one.
- **Cost compounds per step, so a runaway loop is a runaway bill.** AWS's Agent Tokenomics Framework and AgentCore's new per-agent/per-session cost visibility exist because "each step spends tokens, the cost compounds across every session, and small inefficiencies repeat across thousands" of runs. CloudWatch Omni now adds cost thresholds and SLOs with burn rates. A retrospective that only measures quality will miss the quarter's real regression.
- **Shared memory and knowledge graphs are a new failure surface.** Cross-agent semantic memory (AWS) and the Neo4j knowledge-graph agent (Google) let agents resolve cross-system questions — and let one agent's bad write poison every other agent that reads the store. Retrieval correctness becomes a fleet-wide blast radius.
- **Guardrails belong at the boundary, outside the agent's code.** AgentCore policy can now compose third-party guardrails (Lakera, Netskope, Rubrik, SentinelOne, Zscaler) with Bedrock Guardrails, and "enforcement happens outside the agent's code, so teams don't rebuild controls for every application and agents can't bypass them." Per-agent guardrails are the multi-agent anti-pattern.
- **Identity per agent, not per session.** AWS IAM now issues verifiable, SPIFFE-compliant agent/workload identities so each agent's action is attributable in CloudTrail. In a multi-agent desk, "which agent did this" must be answerable before any post-mortem is useful.
- **Self-healing is a platform property, not an agent one.** Google Cloud's networking post describes reliability built from proactive capacity planning, detection and reroute "within a few seconds", and decoupled control/data planes — infrastructure-level resilience, not an agent cleverly retrying. Don't attribute to orchestration what belongs to the platform.
- **Encode your failure patterns so the next incident is cheaper.** An AWS DevOps Agent post shows teams encoding "failure patterns as SKILL.md decision trees", deploying them, and validating them with **induced failures** — the closest thing in the corpus to a failure-mode test suite. (At ZS Associates a custom skill cut root-cause analysis from ~2h to ~1.5h per incident — real, but modest.)
- **Only about half of pilots reach production.** Telia's account: "fewer than half of enterprise AI pilots reach production", and the ones that do are **team-owned** agents behind a shared orchestration layer, identity verified at every hop, a human on every write. Agent count is not the success metric.

## Contrarian angles

1. **More agents is not more resilience — it is more seams.** The corpus's newest releases all govern a *fleet* (registry, quarantine, cost-by-agent, SLOs), which is what you build after coordination cost bites. If a task is served by one augmented call plus one tool (w01), adding a second agent to "divide the work" mostly adds a handoff where a wrong-but-plausible result can enter unnoticed. The retrospective question is not "how many agents can we run" but "which of our v2 flows could collapse back to one agent with no quality loss".
2. **Observability is the actual prerequisite, and most teams skipped it.** You cannot attribute a bad multi-agent answer to a step without per-step traces, and without traces every retry masks the failure it was meant to fix. Agent Registry's shadow-agent detection and the AgentCore cost/observability releases exist precisely because agents were deployed unregistered and unmeasured. If W26 shipped a reference diagram without per-box ownership and trace attribution, the honest Q2 finding is that the diagram is aspirational, not operational.
3. **"Self-healing" and "agentic OS" are being over-claimed as agent intelligence.** The reliability in the corpus comes from boring infra — decoupled control/data planes, append-only event logs, microVM isolation, one-click quarantine — not from agents reasoning their way out of incidents. Treat "the agent recovers itself" as hype until you can point to the checkpoint, the compensation step, or the platform failover that did the recovering. This is also the week to say when *not* to run multiple agents: when a deterministic workflow (w09) would return the same answer cheaper and more testably.

## Design challenge (publish this week)

> Acme triples its agent fleet and its ticket volume in the same quarter. Design the failure-mode plan: which single metric per agent would have caught the first production regression, where the handoff contract lives, and the one failure mode you would induce on purpose in a game day before Q3.

Reference answer ties to the v2 patterns shipped this quarter: supervisor/worker handoff contracts (w15–w16), shared-state discipline on the blackboard (w18), durable checkpoints so a resumed case validates its schema (w19/w23), compensation for partial sagas (w22), the human gate on writes (w24), and per-step attribution for eval (w06/w26).

## Out of scope this week

Production hardening proper (w28+): prompt-injection defense, least-privilege tools, agent identity deep-dive, MCP gateways, offline/online evals, tracing, cost routing, CI/CD. Multi-cloud reference (w51) and ERP integrations (w41+). This brief sets the Q3 agenda; it does not implement it.

## Open questions

- **Where is the Acme handoff contract written down?** The corpus recommends typed inter-agent messages (w20) and shared memory, but names no canonical schema for "what a specialist returns to its supervisor". Open question until the v2 doc names one.
- **What does a multi-agent golden set look like?** W06 raised this for a critic loop; a fleet multiplies it — eval must blame a *box*, and no source gives a sample size, a sampling rate, or a pass threshold for a variable-shape multi-agent path.
- **Which failure mode do you induce first?** The AWS DevOps Agent post validates skills with "induced failures" but publishes no catalogue. A per-quarter game-day list is exactly what the design challenge asks readers to supply.
- **Do per-agent cost/SLO signals catch quality regressions, or only spend?** CloudWatch Omni and AgentCore now surface cost and SLOs; neither source ties a cost spike to a correctness drop, so the correlation is unproven.
- **Shadow-agent quota vs least privilege.** Registry's shadow detection assumes you can enumerate the fleet; the corpus does not say how it treats an agent that is deliberately ephemeral (e.g. an on-demand worker spun from a CLI, as in the AWS Batch post).
