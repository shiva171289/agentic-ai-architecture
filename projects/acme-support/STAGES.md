# Acme Support — stage changelog

Git tags mark each weekly increment on this hub repo: **`stage-wNN`** after merge, plus **`v1`** (w13), **`v2`** (w26), **`v3`** (w39), **`v4`** (w46) at quarter releases.

## Checkout a stage

```bash
git fetch --tags
git checkout stage-w01   # example: Week 1 — augmented LLM
cd projects/acme-support && uv sync --extra dev && uv run pytest
```

Return to latest work: `git checkout main`.

## Released tags

| Tag | Week | Pattern | Summary |
|-----|------|---------|---------|
| [`stage-w01`](https://github.com/shiva171289/agentic-ai-architecture/releases/tag/stage-w01) | w01 | augmented-llm | Keyword retrieval over synthetic policy docs; FAQ answers with a fixed prompt contract (mock LLM, no API keys) |
| `stage-w08` | w08 | plan-and-execute | Approved replacement-parts plan before tool execution |
| `stage-w09` | w09 | agent-or-workflow | Decision matrix for agent vs workflow |
| `stage-w10` | w10 | tool-calling | Typed `get_order_status` with schema validation |
| `stage-w11` | w11 | mcp-servers | MCP-style tool registry |
| `stage-w12` | w12 | agentic-rag | Retrieval gate when thread lacks policy |
| `stage-w13` / **`v1`** | w13 | memory-context | Thread summary + trim; Acme v1 |
| `stage-w14` | w14 | q1-retrospective | Q1 metrics + 10× returns challenge |
| `stage-w15` | w15 | supervisor | Policy vs logistics routing |
| `stage-w16` | w16 | hierarchical-teams | Warranty dispute sub-team |
| `stage-w17` | w17 | handoff-swarm | Tier-2 handoff envelope |
| `stage-w18` | w18 | blackboard | Refund investigation board |
| `stage-w19` | w19 | long-running-background-agents | Case checkpoints |
| `stage-w20` | w20 | a2a-protocol | Typed agent messages |
| `stage-w21` | w21 | event-driven-agents | Idempotent ticket events |
| `stage-w22` | w22 | saga-compensation | Refund + reship saga |
| `stage-w23` | w23 | durable-execution | Durable saga cursor |
| `stage-w24` | w24 | human-in-the-loop | High-value refund approvals |
| `stage-w25` | w25 | kg-rag | Product–symptom–policy graph |
| `stage-w26` / **`v2`** | w26 | multi-agent-reference | Acme v2 platform map |

## Week log

| Week | Summary |
|------|---------|
| w01 | Augmented LLM: keyword retrieval over synthetic policy docs + prompt contract for FAQ answers |
| w02 | Prompt chaining: classify intent (billing vs product) then specialized answer prompt |
| w03 | Routing: fast vs capable mock model paths based on complexity heuristics |
| w04 | Parallelization: concurrent policy retrieval + order snippet before synthesis |
| w05 | Orchestrator-workers: orchestrator decomposes the request into policy + order lookup workers at runtime, merges attributable results before synthesis |
| w06 | Evaluator-optimizer: draft reply graded against the policy store, one rewrite when the critic cites a violation, verdict emitted per attempt |
| w07 | ReAct loop: bounded reason → act → observe loop with a single read-only `get_order_status` tool; the agent decides whether the lookup is needed, calls are checked before execution, cap owned by code |
| w08 | Plan-and-execute: approved multi-step replacement-parts plan before tool execution |
| w09 | Agent vs workflow decision matrix documented for refunds and lookups |
| w10 | Tool calling: `get_order_status` with schema validation and allowlist |
| w11 | MCP registry for orders, policies, and gated ticket writes |
| w12 | Agentic RAG: agent gates when retrieval runs |
| w13 | Thread memory with rolling summary and token budget trims |
| w14 | Q1 retrospective and 10× returns design challenge |
| w15 | Supervisor routes to policy and logistics specialists |
| w16 | Hierarchical warranty dispute sub-team under supervisor |
| w17 | Handoff envelope for human tier-2 with trace attached |
| w18 | Blackboard for shared refund investigation state |
| w19 | Durable background case agent with checkpoints |
| w20 | Typed A2A messages between policy and logistics agents |
| w21 | Event-driven automations on `ticket.created` |
| w22 | Refund + reship saga with compensation steps |
| w23 | Durable orchestration cursor for saga replay |
| w24 | Human-in-the-loop approval for high-value refunds |
| w25 | Knowledge-graph retrieval across product–symptom–policy |
| w26 | Multi-agent reference architecture map for Acme v2 |
| w27 | Q2 retrospective: fleet failure-mode catalogue and design challenge |
| w28 | Prompt injection defense: sanitize the customer email at the boundary before the agent reads it |
| w29 | Least-privilege tools: bind each specialist role to its own tool surface and enforce the scope at the resource |
| w30 | Agent identity: each specialist acts as its own non-human principal with a short-lived keyless credential and an audit actor per call |
| w31 | Central MCP gateway: front the w11 MCP registry with one governed entry that decides identity, per-tool policy, and audit at the boundary; the agent stays a caller |
