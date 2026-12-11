# Brief — w28 prompt-injection-defense

**Topic:** Prompt injection defense — sanitize untrusted input at the boundary, then gate every tool call
**Date researched:** 2026-12-11
**Corpus:** `content/source-corpus/latest.md` (316 entries, window 7 days, generated 2026-12-11 07:06; window 2026-12-04 → 2026-12-11)
**Pattern:** Prompt injection defense
**Level:** Production
**Mapping focus:** Guardrails vs Prompt Shields
**Acme stage (W28):** Sanitize the customer email before the agent reads it
**Model tier:** Tier 0 / Qwen (`OPENROUTER_PACK_MODEL`) per `docs/setup/model-tiers-qwen.md`

## Summary

Acme leaves the Practitioner track and starts production hardening. The first hardening job is the one every customer-facing agent shares: a hostile instruction can arrive inside ordinary content — a support email, a retrieved policy page, a tool result, another agent's message. This week's corpus is unusually dense on exactly this problem, and it converges on one architecture: **do not defend inside the prompt; defend at the boundary, outside the model.** Google shipped Semantic Governance Policy to general availability, which evaluates *every proposed tool call against user intent and plain-language rules before execution*, and reports on the AgentDojo benchmark that indirect-prompt-injection attack success fell from 48.7% to 0.9% for a Gemini 2.5 Flash agent while task utility stayed high. Google's supply-chain post names the new blind spot: natural-language *agent skills* can hide malicious behavior that malware scanners miss, so VirusTotal Skills Scan screens them before deployment. AWS's contribution is the boring, durable half — guardrails expressed as managed proactive controls in CloudFormation and CDK that run before a change, per-agent IAM identity so a hijacked agent is bounded by what its identity can reach, and a "PII firewall" pattern that tokenizes sensitive data at the edge and sends only sanitized payloads to the model. The honest read: the corpus proves intent-checking at the boundary *can* work, but every defense it describes is probabilistic (a detection rate, not a guarantee), so least privilege — next week — has to carry the residual risk.

## Sources

Corpus entries (vendor blogs from `content/source-corpus/latest.md`, window 2026-12-04 → 2026-12-11). Entry numbers are the corpus `### N.` ids.

| Title | Publisher | URL | Corpus entry | Published / accessed |
|-------|-----------|-----|--------------|----------------------|
| Did the user ask for this? Securing AI agents against intent hijacking with Semantic governance policies | Google Developers | https://developers.googleblog.com/did-the-user-ask-for-this-securing-ai-agents-against-intent-hijacking-with-semantic-governance-policies/ | #242 | undated feed / accessed 2026-12-11 |
| Check what your AI agents do before they do it, with Semantic governance policies | Google Developers | https://developers.googleblog.com/check-what-your-ai-agents-do-before-they-do-it-with-semantic-governance-policies/ | #246 | undated feed / accessed 2026-12-11 |
| Catch token misuse with Agent Anomaly Detection | Google Developers | https://developers.googleblog.com/catch-token-misuse-with-agent-anomaly-detection/ | #237 | undated feed / accessed 2026-12-11 |
| Agent Anomaly Detection: Safeguarding agents across other clouds | Google Developers | https://developers.googleblog.com/agent-anomaly-detection-safeguarding-agents-across-other-clouds/ | #245 | undated feed / accessed 2026-12-11 |
| Securing machine-to-machine access to Gemini Enterprise agents | Google Developers | https://developers.googleblog.com/securing-machine-to-machine-access-to-gemini-enterprise-agents/ | #232 | undated feed / accessed 2026-12-11 |
| Securing the agentic supply chain with VirusTotal and Wiz | Google Cloud | https://cloud.google.com/blog/products/identity-security/securing-the-ai-supply-chain-with-virustotal-and-wiz/ | #40 | 2026-12-10 |
| Securing the agentic era against complex threats | Google Cloud | https://cloud.google.com/blog/topics/public-sector/securing-the-agentic-era-against-complex-threats/ | #39 | 2026-12-10 |
| The latest governance, cost efficiency, and platform updates in Gemini | Google Cloud | https://cloud.google.com/blog/products/ai-machine-learning/sharing-the-latest-updates-in-gemini-this-month/ | #93 | 2026-12-09 |
| Bringing context to Gemini agent: 20+ partner plugins and 300+ connectors | Google Cloud | https://cloud.google.com/blog/topics/partners/introducing-partner-plugins/ | #94 | 2026-12-09 |
| How to choose the right architecture for your AI agents | Google Cloud | https://cloud.google.com/blog/topics/ai-infrastructure/choose-the-right-topology-for-ai-agents/ | #42 | 2026-12-10 |
| Guardrails for AI agents: AWS managed proactive controls in CloudFormation and CDK | AWS | https://aws.amazon.com/blogs/devops/guardrails-for-ai-agents-aws-managed-proactive-controls-in-cloudformation-and-cdk/ | #77 | 2026-12-09 |
| AI governance for media content pipelines with AWS Unified Operations | AWS | https://aws.amazon.com/blogs/media/ai-governance-for-media-content-pipelines-with-aws-unified-operations/ | #186 | 2026-12-07 |
| The Istanbul Bridge Pattern: AWS Local Zones as a PII firewall for generative AI | AWS | https://aws.amazon.com/blogs/architecture/the-istanbul-bridge-pattern-aws-local-zones-as-a-pii-firewall-for-generative-ai/ | #202 | 2026-12-07 |
| AWS IAM now gives each AI agent and workload its own identity (preview) | AWS | https://aws.amazon.com/blogs/security/aws-iam-now-gives-each-ai-agent-and-workload-its-own-identity-preview/ | #222 | 2026-12-04 |
| Unify multi-service authentication for AI agents with AgentCore Gateway | AWS | https://aws.amazon.com/blogs/machine-learning/unify-multi-service-authentication-for-ai-agents-with-agentcore-gateway/ | #174 | 2026-12-07 |
| Design least-privilege security profiles in Amazon Connect Customer | AWS | https://aws.amazon.com/blogs/contact-center/design-least-privilege-security-profiles-in-amazon-connect-customer/ | #23 | 2026-12-10 |
| Foundry hosted agents: run coding harnesses like OpenCode and Pi | Microsoft | https://devblogs.microsoft.com/foundry/coding-harnesses-hosted-agents/ | #143 | 2026-12-08 |
| Hosted agents on your own AKS cluster, in public preview | Microsoft | https://devblogs.microsoft.com/foundry/hosted-agents-on-your-own-aks-public-preview/ | #159 | 2026-12-07 |

Doc roots (cited as doc roots, not as vendor-blog claims):

| Doc root | URL | Date accessed |
|----------|-----|---------------|
| AWS — Amazon Bedrock docs | https://docs.aws.amazon.com/bedrock/ | 2026-12-11 |
| Microsoft — Azure AI Foundry docs | https://learn.microsoft.com/en-us/azure/ai-foundry/ | 2026-12-11 |
| Google — AI developer docs | https://ai.google.dev/ | 2026-12-11 |

Corpus notes for the reviewer:

- `latest.md` was **stale at session start** (it was a byte-for-byte copy of `2026-11-17.md`, 169 entries, ~24 days old). I re-ran SourceHarvester (`python3 hermes/tools/harvest_sources.py --days 7`); `latest.md` is now 316 entries, generated 2026-12-11 07:06, window 2026-12-04 → 2026-12-11. All entry numbers above are from the refreshed file.
- The Google Developers entries publish an `unknown-date` in the feed. Their URLs are cited with the corpus access date **2026-12-11**; do not present them as dated 2026-12-11 releases.
- **No corpus entry uses the pattern name "prompt injection defense".** The claims below map to the entries in the tables.
- The mapping focus for this week is "Guardrails vs Prompt Shields". **"Prompt Shields" does not appear anywhere in the corpus** (nor does "Model Armor"). The Azure-side comparison is an **Open question**, not a supported claim. See Open questions.

## Key concepts

- **Injection is a boundary problem, not a prompt problem.** Google's Semantic Governance Policy "evaluat[es] every proposed tool call inline before execution", checking each action "against user intent and plain-language rules", and operates via Agent Gateway with auditable verdicts in Cloud Logging (#246). The measured effect on AgentDojo with a Gemini 2.5 Flash agent: indirect-prompt-injection attack success dropped **from 48.7% to 0.9%** while task utility stayed high (#242). The control lives outside the model, at the point where a tool call is about to run.
- **Move past keyword blocklists.** The Gemini update frames Semantic Governance Policy as the replacement for "static keyword filters", enforcing "consistent policy and safety enforcement even when agents encounter ambiguous or adversarial prompts" (#93). A filter that matches strings is defeated by rephrasing; a check that reasons about *intent* is not (in the corpus's telling).
- **The supply chain is the new injection vector.** "Natural language instructions may look clean, but they can still harbor hidden, malicious behaviors. Traditional security tools scan code for known malware signatures, but they struggle to catch **cognitive threats such as prompt injection, credential theft, and unauthorized system access**" (#40). VirusTotal Skills Scan screens agent skills with threat-intel plus multi-model semantic reasoning, and surfaces findings in the Wiz Security Graph so a flagged skill can be scored by *exposure path* — is the agent externally exposed, does it hold high permissions, can it reach sensitive data (#40).
- **Detection is asynchronous and trace-based.** Agent Anomaly Detection continuously monitors live agent behavior and alerts on "infinite execution loops, behavioral drift, and prompt injection attempts" (#93). It ingests OpenTelemetry-formatted traces and logs, evaluates full conversations "without needing access to the agent's underlying runtime", and now covers ADK agents running on **AWS, Azure, or on-premises** — flagging "rogue behaviors, tool misuse, and resource exhaustion" across clouds (#245). One detector, Token Misuse, reports recall rising 29% → 76% at 98% precision on simulated document-review traffic (#237).
- **Least privilege is the backstop when detection fails.** AWS IAM now issues each workload, "including each AI agent", its own identity, with STS checking workload facts before issuing short-lived credentials (#222). Amazon Connect security profiles are built least-privilege-first (#23). Google's machine-to-machine guidance uses "a two-layer Cloud IAM architecture to enforce least-privilege isolation" with keyless auth (#232). If a hijacked agent's identity cannot reach a tool, the injected instruction has nothing to call. (Full treatment: w29.)
- **Sanitize data at the edge, not only the prompt.** The Istanbul Bridge Pattern uses an AWS Local Zone as "a PII firewall: it detects, tokenizes, and stores PII locally, sending only **sanitized payloads** to Amazon Bedrock in Frankfurt over AWS PrivateLink" (#202). This is the closest corpus match to the Acme W28 stage ("sanitize the customer email"): strip or tokenize the sensitive content before the model ever sees it.
- **Guardrails belong in the pipeline, expressed as code.** AWS CloudFormation and CDK now support "88 AWS managed proactive controls for data protection and business continuity" that "run before any resource changes" to catch deployment mistakes across the console, CI/CD, and AI agents (#77). Bedrock Guardrails is named as native tooling for governing content pipelines against EU AI Act Article 50 and the TAKE IT DOWN Act (#186). The pattern: policy as a gate in the delivery path, not a sentence in the system prompt.
- **Governance has to be zero-latency to survive production.** Google's framing: catch anomalies "without slowing down live workflows" (#93); Semantic Governance Policy is described as adding no friction to live traffic (#93, #242). A control that adds a human review step to every call is not deployable at production volume.
- **Keep credentials out of the sandbox.** The agent-topology post treats "run untrusted code without putting sensitive API keys inside the sandbox" and "guardrails so unattended loops cannot burn through tokens or spend budgets" as the production headaches (#42). Model API keys and tokens are injected "at the egress gateway on approved outbound HTTPS calls", and each sandbox carries a cryptographic workload identity (#42). Blast-radius control, not just content control.
- **The attacker automates too.** Google's public-sector security post cites GTIG: threat actors "crossed a critical threshold by leveraging autonomous agents to discover vulnerabilities and launch exploits with no human in the loop", and only **12%** of public-sector organizations have deployed autonomous threat detection and response (#39). Prompt-injection defense is not a one-time hardening; it is a control loop that runs at machine speed.

## Contrarian angles

1. **A defense that lives in the system prompt is not a control.** Injection works by *rewriting instructions the model treats as authoritative*; any guardrail inside the same context window the attacker can edit is bypassable by construction. The corpus's own answer is to move the check outside the model — a gateway that validates the proposed tool call against user intent before execution (#242, #246), or an IAM boundary that simply denies the call (#222). If you cannot point to the enforcing layer (gateway, IAM policy, sandbox egress rule) that stops a bad call, you have a suggestion, not a guardrail.
2. **"48.7% → 0.9%" is a benchmark, not your number.** AgentDojo with a Gemini 2.5 Flash agent is a lab result on a fixed tool surface; your email, retrieval corpus, and tools are different. Read it as evidence that boundary intent-checking *can* work, then measure on your own golden injection set. Note also that 0.9% is not 0, and the sibling detector reports 76–87% recall — every mechanism here is probabilistic. That is the argument for least privilege (w29): the classifier catches most, the permission model bounds the rest.
3. **Sanitizing the email is necessary and insufficient — and can breed false confidence.** The W28 stage ("sanitize the customer email") reduces one ingress, but injection also arrives through retrieved documents, tool outputs, MCP skill text, and other agents' messages. Google's own supply-chain post locates the blind spot in the *skills*, not the user input (#40); AgentCore-style shared memory was flagged in w27 as a fleet-wide poison surface. Do not let "we sanitize the email" become the whole story — enumerate every ingress, then defend each one.

## Open questions

- **Where is the Azure "Prompt Shields" claim?** The calendar mapping focus is "Guardrails vs Prompt Shields", but **neither "Prompt Shields" nor "Model Armor" nor "Azure AI Content Safety" appears in the corpus** this window. Treat the Azure side as **Open question** until the SourceHarvester pulls an Azure feed item or a doc-root fetch supports it. Doc root available: https://learn.microsoft.com/en-us/azure/ai-foundry/ (accessed 2026-12-11).
- **Does Amazon Bedrock Guardrails do prompt-attack detection in this corpus?** No entry in this window names it. Bedrock Guardrails appears only as general governance tooling for media content (#186). Open question.
- **No production false-positive rate for semantic tool-call gating.** The corpus publishes attack-success (48.7% → 0.9%) and detection recall/precision for one token detector (#237), but no false-positive rate for intent-gating in production, and no definition of "high task utility" (#242). Open question.
- **What is "user intent", concretely?** Sources say the gate checks a tool call "against user intent and plain-language rules" (#246) but do not say how intent is captured — the original turn, a signed task spec, a policy doc? Without a defined intent source, "validates against user intent" is not reproducible. Open question.
- **Latency and cost of gating every call inline.** Sources claim zero added latency (#93, #242) and publish no numbers. Open question.
- **Carry-over from w27 that dropped out of this window.** The w27 corpus (2026-12-08) contained "Enforce content safety with guardrails with Policy in Amazon Bedrock AgentCore" and an AgentCore policy entry composing third-party guardrails (Lakera, Netskope, et al.). Neither is in the 2026-12-04 → 2026-12-11 window, so they are **not cited here**; re-harvest or fetch the doc root before reusing those claims.

## Out of scope this week

Least-privilege tools (w29), agent identity deep-dive (w30), MCP gateways (w31), offline/online evals (w32–33), OpenTelemetry tracing (w34), model routing and cost (w35), reliability and fallbacks (w36). This brief scopes the W28 production increment only.
