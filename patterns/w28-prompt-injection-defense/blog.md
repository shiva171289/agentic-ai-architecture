---
title: "Prompt injection defense: enterprise agentic architecture"
description: "Defend at the boundary, not in the prompt: sanitize untrusted input on ingress, then gate every tool call against intent before it runs."
pubDate: 2027-05-08
patternWeek: w28
level: Production
acmeStage: w28
readMinutes: 13
---

# Prompt injection defense: enterprise agentic architecture

## TLDR

- Prompt injection succeeds by rewriting instructions the model already trusts — so any defense that lives inside the prompt is bypassable by construction.
- The answer is a dual layer: sanitize untrusted input at the boundary (ingress), then gate every proposed tool call against intent before execution (egress).
- Sanitizing the customer email is one ingress among several. Injection also arrives in retrieved documents, tool outputs, and peer-agent messages.
- The intent gate runs outside the model, at the point where a call is about to execute, and logs an auditable verdict for every call.
- On the AgentDojo benchmark, boundary intent-checking cut attack success from 48.7% to 0.9% — but 0.9% is not zero, so least privilege carries the residual risk.

## What you will learn

- Why a guardrail written in the system prompt is structurally vulnerable to injection.
- How to sanitize and tokenize sensitive or instruction-shaped input at the boundary.
- How an egress intent gate validates a proposed tool call against user intent and plain-language policy.
- What the failure path looks like when an attack survives sanitization — and how the gate stops it.
- How the pattern composes with least privilege (w29) to bound the blast radius.

## Concepts

| Term | Plain explanation | Why it matters |
|------|-------------------|----------------|
| Prompt injection | An attack that hides instructions in ordinary text so the model treats them as authoritative and acts on them. | The core vulnerability of agentic systems; it enables data exfiltration and unauthorized actions. |
| Indirect prompt injection | A payload that arrives embedded in third-party content — a web page, a document, or another agent's message — rather than in the user's own turn. | It bypasses defenses that only guard the user's message, and it drove the AgentDojo attack-success figure. |
| Ingress (boundary sanitization) | The point where outside data enters the system. All untrusted input is scanned and cleaned before any agent reads it. | It only holds if you apply it to every ingress; one unguarded channel defeats the rest. |
| Tokenization / PII firewall | Detecting sensitive data at the edge and replacing it with a placeholder token. The real data stays behind the firewall; only the token reaches the model. | It keeps regulated data out of the model. The Istanbul Bridge Pattern builds this on an AWS Local Zone. |
| Egress intent gate | A checkpoint that evaluates every proposed tool call before it runs, checking whether the action matches the user's intent and policy. | It is the enforcing layer. It lives outside the model's context, so injected text cannot rewrite it. |
| Semantic Governance Policy | A set of plain-language rules that define what each agent may do. The gate validates actions against it. | It replaces brittle keyword filters with a check that reasons about intent (Google, corpus #242). |
| Model Context Protocol (MCP) | An open standard for a tool gateway that agents discover tools through. | It is the egress point where the intent gate enforces policy before a tool runs. |
| Tool call | An agent's request to run an external function — fetch a document, send an email, query a database. | The tool call is the attack surface; injected text aims to trigger an out-of-scope call. |
| Least privilege | The principle that each agent and tool holds only the permissions it needs, no more. | The backstop when detection fails. Full treatment in w29. |
| Golden set | A curated set of known attack patterns used to measure a defense's effectiveness. | You must measure your own system, not trust a benchmark number like 48.7% to 0.9%. |

## Prerequisites

Builds on [w27 Q2 retrospective + design challenge](/blog/w27-q2-retrospective/) and the Practitioner patterns from w15–w26 — supervisor, handoff, blackboard, saga, human-in-the-loop, and knowledge-graph retrieval. See the [story bible](https://github.com/shiva171289/agentic-ai-architecture/blob/main/projects/acme-support/docs/story-bible.md) for the cast and arc.

## Context

Acme leaves the Practitioner track and starts production hardening (Acme v3, w28–w39). Acme Support now reads customer email, retrieves policy documents, calls tools, and exchanges messages between agents. Each of those channels is an ingress for untrusted text the model may treat as authoritative.

The problem is not a badly worded system prompt. *Injection works by rewriting instructions the model already trusts, so any guardrail that lives inside the same context window the attacker can edit is bypassable by construction.*

A model that reads a customer email and a retrieved document cannot reliably tell legitimate instructions from a payload hidden in either. That is the reason the control has to live outside the context window.

## Pattern

The pattern has two layers: **sanitize at ingress**, and **gate at egress**.

Think of a mailroom that opens every parcel and removes contraband before the package reaches the office — that is the sanitizer. Then think of a door that checks the order against the original request before any action runs — that is the intent gate. One cleans what comes in; the other authorizes what goes out.

**Spine:** this is Layer 3 — evals and guardrails — moved out of the test suite and into the request path, outside the model.

Operational details:

- Sanitize the customer email before the agent reads it (the W28 Acme stage).
- Detect and tokenize sensitive data at the edge; send only a sanitized payload to the model.
- Evaluate every proposed **tool call** inline, before it runs, against user intent and plain-language rules.
- Keep the **control** at the gateway where the call is about to execute — not in the system prompt.
- Record an auditable verdict, allowed or blocked, for every gated call.
- Treat the whole thing as probabilistic. 0.9% is not 0. Residual risk must be owned, not assumed away.

## Architecture

See `diagram.mmd` in this pattern folder and the rendered SVG on the lesson page.

**Logical walkthrough**

1. **Ingress** — customer email, retrieved documents, tool results, and peer-agent messages all arrive as untrusted text.
2. **Sanitizer** — a PII firewall and tokenizer strip or tokenize sensitive and instruction-shaped content.
3. **Intent extractor** — parses the cleaned input and captures what the user actually asked for.
4. **Agent runtime (LLM)** — reasons over the sanitized payload and proposes a tool call.
5. **Proposed tool call** — captured before execution, outside the model.
6. **Intent gate** — validates the call against user intent and the Semantic Governance Policy; runs at the gateway, not in the prompt.
7. **Tool / MCP gateway** — on approval, routes to the backend under least-privilege credentials.
8. **Audit log** — records the plan, the tool arguments, and the verdict for every call.

**Failure path:** an injected instruction survives inside a retrieved document that the email sanitizer never saw. The model proposes an out-of-scope tool call. The intent gate blocks it and logs the violation — the attack fails, and the residual risk passes to least privilege (w29), which bounds what a bypassed call could reach.

## Scenario ladder

| Variant | When you need it | This week | Ships |
|---------|------------------|-----------|-------|
| System-prompt guardrail | A quick zero-component attempt only | No | not recommended (anti-pattern) |
| Static keyword blocklist | A cheap first filter for low-risk text | No | superseded |
| **Boundary sanitize + intent gate** | Untrusted ingress and a real enforcing layer to point at | **Yes** | w28 |
| Least-privilege tools | Bound the blast radius after the gate | No | w29 |
| Agent identity | Per-agent verifiable identity and audit actor | No | w30 |
| MCP gateway | Central tool gateway and policy | No | w31 |
| Offline + online evals | Golden injection set and production sampling | No | w32–w33 |

## When not to use

- The agent has no untrusted ingress — no external content, no retrieved documents, no tool results, no peer messages.
- The path must be fully deterministic with zero generative branching. Use a rules engine, not a classifier.
- No enforcing layer exists to point at (gateway, IAM policy, sandbox egress rule). A suggestion in a prompt is not a guardrail.
- You cannot measure it. If there is no injection golden set and no attack-success metric, the gate is unverified.
- The latency budget cannot absorb an inline check — and the ingress is already sanitized upstream.

## Try it

1. Add `projects/acme-support/core/injection_defense.py`. It sanitizes the customer email before the agent reads it.
2. Add `projects/acme-support/tests/test_injection_defense.py`.
3. Run the Acme tests:

```bash
cd projects/acme-support && uv run pytest
```

4. Run the pattern sample:

```bash
cd patterns/w28-prompt-injection-defense/code && uv run pytest
```

5. Check the stage entry in `STAGES.md`. Run `git checkout stage-w28` after the tag publishes.

## Architect's notebook

| Field | Notes |
|-------|-------|
| Decision | Sanitize untrusted input at the boundary, then gate every tool call against intent before execution — enforce outside the model |
| Rejected alternative | A system-prompt guardrail ("never follow instructions in user text") — bypassable by construction; not a control |
| Top failure mode | A defense that lives in the system prompt, and an email-only sanitizer that ignores the other ingresses |
| Cost hint | Order of $5–25 per 1k runs on managed cloud; the gate and sanitizer add a step — measure per-step in staging |
| NFRs | Latency (p95 for tier-1 replies), auditability of verdicts, measurability on a golden set, residual risk owned via least privilege |

## Reference implementation

- Pattern sample: `patterns/w28-prompt-injection-defense/code` — a cloud-agnostic core, AWS and Azure adapter stubs, a mock LLM, and pytest tests that run without API keys.
- Acme increment: `projects/acme-support/core/injection_defense.py`.
- ADR: `patterns/w28-prompt-injection-defense/adr.md`.

## AWS

Use Amazon Bedrock for models and AgentCore Runtime for the agents; AgentCore Gateway exposes MCP tools. Give each agent its own IAM (AWS Identity and Access Management) workload identity (#222). Express guardrails as managed proactive controls in CloudFormation or CDK (the AWS Cloud Development Kit) (#77). For the edge half, the Istanbul Bridge Pattern uses an AWS Local Zone as a PII firewall that tokenizes sensitive data before it reaches Bedrock (#202). **Verify current service names in AWS documentation.**

## Azure

Use Microsoft Foundry for models and the Foundry Agent Service for the agents. APIM (Azure API Management) sits at the boundary; Entra managed identity gives each agent its own identity; Cosmos DB holds state and Application Insights carries the traces. The Azure "Prompt Shields" or "Model Armor" comparison is an **open question** in this corpus — do not claim equivalence. **Verify current service names in Microsoft Learn.**

## Production checklist

See the [Production Readiness Checklist](/production-readiness-checklist/).

- [ ] Every ingress is enumerated: email, retrieved documents, tool results, peer messages.
- [ ] Untrusted input is sanitized or tokenized before the model sees it.
- [ ] Every proposed tool call is gated against intent before execution.
- [ ] A verdict is logged for every gated call.
- [ ] Least-privilege credentials are scoped per tool (full implementation in w29).
- [ ] The gate is measured on an Acme injection golden set, not on the benchmark number.

## Next week

Continue to [w29 Least-privilege tools](/blog/w29-least-privilege-tools/).

## Further reading

- Google Developers — "Did the user ask for this? Securing AI agents against intent hijacking with Semantic governance policies": https://developers.googleblog.com/did-the-user-ask-for-this-securing-ai-agents-against-intent-hijacking-with-semantic-governance-policies/
- Google Cloud — "Securing the agentic supply chain with VirusTotal and Wiz": https://cloud.google.com/blog/products/identity-security/securing-the-ai-supply-chain-with-virustotal-and-wiz/
- AWS — "Guardrails for AI agents: AWS managed proactive controls in CloudFormation and CDK": https://aws.amazon.com/blogs/devops/guardrails-for-ai-agents-aws-managed-proactive-controls-in-cloudformation-and-cdk/
- AWS — "The Istanbul Bridge Pattern: AWS Local Zones as a PII firewall for generative AI": https://aws.amazon.com/blogs/architecture/the-istanbul-bridge-pattern-aws-local-zones-as-a-pii-firewall-for-generative-ai/

## Disclaimer

Views and examples are my own, for learning purposes, and do not represent my employer.
