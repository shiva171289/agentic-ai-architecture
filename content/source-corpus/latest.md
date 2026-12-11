# Vendor source corpus

**Generated (UTC):** 2026-12-11 07:06
**Window:** last 7 days
**Keyword filter:** (none — all items in window)

Use this file for grounding. Do not cite vendor claims that are not supported here or in official doc roots.

Config: `hermes/sources/verified-sources.json` (version 3)

## Entries

### 1. Protect Aurora DSQL clusters with point-in-time recovery

- **Publisher:** AWS (`aws-database-blog`)
- **URL:** https://aws.amazon.com/blogs/database/protect-aurora-dsql-clusters-with-point-in-time-recovery/
- **Published:** 2026-12-11

Amazon Aurora DSQL now supports native point-in-time recovery (PITR): continuous backup
of every committed change, with restores to any nanosecond within a 1 to 35 day recovery
period. Learn how PITR works, how to turn it on, how to restore single-Region and multi-
Region clusters and deleted clusters, and how to control access with IAM.

### 2. Time travel for Apache Iceberg tables in Amazon Redshift

- **Publisher:** AWS (`aws-big-data-blog`)
- **URL:** https://aws.amazon.com/blogs/big-data/time-travel-for-apache-iceberg-tables-in-amazon-redshift/
- **Published:** 2026-12-11

Amazon Redshift now supports querying historical data in Apache Iceberg tables with the
AS OF TIMESTAMP clause. This post explains how Iceberg time travel works in Amazon
Redshift and walks through use cases including week-over-week trend analysis, recovering
from a bad write, syncing only changed rows, and auditing an AI agent's changes.

### 3. Running Frontier-Class AI Models Across 8 NVIDIA DGX Spark Nodes

- **Publisher:** NVIDIA (`nvidia-developer-blog`)
- **URL:** https://developer.nvidia.com/blog/running-frontier-class-ai-models-across-8-nvidia-dgx-spark-nodes/
- **Published:** 2026-12-10

AI developers aren’t just running a single model anymore—they’re orchestrating multiple
models in parallel, chaining inference calls, and experimenting...

### 4. Turn your newsletter into a conversation with Amazon SES and Amazon Bedrock AgentCore

- **Publisher:** AWS (`aws-messaging-targeting-blog`)
- **URL:** https://aws.amazon.com/blogs/messaging-and-targeting/turn-your-newsletter-into-a-conversation-with-amazon-ses-and-amazon-bedrock-agentcore/
- **Published:** 2026-12-10

A newsletter usually can't be replied to. Amazon SES Autonomous Replies changes that: a
reader replies to your email with a question and gets an answer in the same thread,
built by a reply engine you choose. This post shows how it works and walks through the
AnyCompany City Tours sample, with an agent on Amazon Bedrock AgentCore.

### 5. Introducing Amazon SES Autonomous Replies: Bring AI agents into your email conversations

- **Publisher:** AWS (`aws-messaging-targeting-blog`)
- **URL:** https://aws.amazon.com/blogs/messaging-and-targeting/introducing-amazon-ses-autonomous-replies-bring-ai-agents-into-your-email-conversations/
- **Published:** 2026-12-10

Amazon SES Autonomous Replies turns the email you send into two-way conversations
answered by your AI agent in the same thread. Choose an AI agent on Amazon Bedrock
AgentCore or an AWS Lambda function, and Amazon SES matches each reply to its
conversation, hands it to your agent, and sends the answer back.

### 6. Turn usage signals into answers with Computer, by DevRev, in Genie One

- **Publisher:** Databricks (`databricks-blog`)
- **URL:** https://www.databricks.com/blog/turn-usage-signals-answers-computer-devrev-genie-one
- **Published:** 2026-12-10

From signal to story in Genie OneGenie One gives business teams plain-language answers
from their governed data...

### 7. How Jamf built an agentic AI assistant with Amazon Bedrock AgentCore

- **Publisher:** AWS (`aws-ml-blog`)
- **URL:** https://aws.amazon.com/blogs/machine-learning/how-jamf-built-an-agentic-ai-assistant-with-amazon-bedrock-agentcore/
- **Published:** 2026-12-10

Jamf built a production agentic AI assistant on AWS that lets IT administrators query
their Apple device fleet in natural language. This post walks through how Jamf built,
migrated, and scaled it using Amazon Bedrock, Strands Agents SDK, and Amazon Bedrock
AgentCore, with the multi-tenant security and observability behind it.

### 8. Accelerating Financial Services workflows with AWS Quick for Industries

- **Publisher:** AWS (`aws-industries-blog`)
- **URL:** https://aws.amazon.com/blogs/industries/accelerating-financial-services-workflows-with-aws-quick-for-industries/
- **Published:** 2026-12-10

AWS Quick for Industries gives financial services teams a running start on agentic AI,
with starter packages of pre-built agents, skills, and ISV connectors. This post walks
through four Financial Services use cases: post-trade reconciliation, investment
research, portfolio construction, and intelligent underwriting.

### 9. Power Genie Agents with SNOMED CT and other industry ontologies

- **Publisher:** Databricks (`databricks-blog`)
- **URL:** https://www.databricks.com/blog/power-genie-agents-snomed-ct-and-other-industry-ontologies
- **Published:** 2026-12-10

Healthcare and life sciences organizations are accelerating and standardizing their...

### 10. Build conversational voice agents on WebRTC with Amazon IVS

- **Publisher:** AWS (`aws-ml-blog`)
- **URL:** https://aws.amazon.com/blogs/machine-learning/build-conversational-voice-agents-on-webrtc-with-amazon-ivs/
- **Published:** 2026-12-10

Learn how to build a conversational voice agent on WebRTC with Amazon IVS Real-Time
Streaming and Amazon Nova 2.5 Sonic. A headless Linux Go service joins an Amazon IVS
stage, receives browser audio over WebRTC, and connects to Nova 2.5 Sonic through Amazon
Bedrock to deliver low-latency, real-time conversations.

### 11. Amazon OpenSearch Service supports intelligent ingestion of structured data from Amazon S3

- **Publisher:** AWS (`aws-whats-new`)
- **URL:** https://aws.amazon.com/about-aws/whats-new/2026/12/amazon-opensearch-intelligent-ingestion-domain-structured-data-s3
- **Published:** 2026-12-10

Amazon OpenSearch Service managed domains now support intelligent ingestion for
structured data in Amazon S3. Intelligent ingestion is a native capability that makes
data searchable in your domain without building or running an ingestion pipeline. In the
AWS Management Console, choose your domain, point to your S3 bucket, and start ingestion
in one click, or start it with a single API call. Intelligent ingestion reads records
from JSON, NDJSON, and JSON array objects in S3, and applies the transformations you
select and indexes the results into your domain. You can also generate sparse vector
embeddings during ingestion through automatic semantic enrichment, so the same records
support semantic search alongside keyword queries and aggregations. Use an ingestion job
to migrate or backfill existing data, or an ingestion stream to keep an index in sync as
new logs, events, and records arrive in S3. Source buckets can be in the same AWS
account as the domain or in a different one. Because intelligent ingestion is native to
the domain, access is governed by the domain's fine-grained access control and customers
don't need to manage network configurations. Processing scales with your workload within
the compute capacity of your domain instances, and stop consuming processing when
ingestion completes. Intelligent ingestion for managed domains is available in seven AWS
Regions: US East (N. Virginia), US East (Ohio), US West (Oregon), Europe (Ireland),
Europe (Frankfurt), Europe (Stockholm), and Asia Pacific (Tokyo). To get started, open
your domain in the Amazon OpenSearch Service console and choose the Ingestion tab. To
learn more, see Intelligent ingestion in the Amazon OpenSearch Service Developer Guide
and the Amazon OpenSearch Service product page.

### 12. Part 2: Optimizing FSx for Lustre for Large-Scale LLM Training

- **Publisher:** AWS (`aws-hpc-blog`)
- **URL:** https://aws.amazon.com/blogs/hpc/part-2-optimizing-fsx-for-lustre-for-large-scale-llm-training/
- **Published:** 2026-12-10

This post references AWS ParallelCluster. Check out AWS Parallel Computing Service (AWS
PCS), our new managed Slurm service for running HPC and AI workloads on AWS. This is the
second post discussing how AWS and Didim365 enabled Korean AI researchers to provide
robust resources for high-performance compute as part of the Korean Government national
AI […]

### 13. Develop NVIDIA OptiX Applications Faster with MockOptix

- **Publisher:** NVIDIA (`nvidia-developer-blog`)
- **URL:** https://developer.nvidia.com/blog/develop-nvidia-optix-applications-faster-with-mockoptix/
- **Published:** 2026-12-10

AI coding agents can quickly refactor your NVIDIA OptiX application or add a new
feature. A change to an API call or the contents of a complex structure can...

### 14. How Databox built personalization into Genie with Amazon Bedrock AgentCore Memory

- **Publisher:** AWS (`aws-ml-blog`)
- **URL:** https://aws.amazon.com/blogs/machine-learning/how-databox-built-personalization-into-genie-with-amazon-bedrock-agentcore-memory/
- **Published:** 2026-12-10

Databox gave Genie, its AI analyst, long-term memory with Amazon Bedrock AgentCore
Memory, so it carries each user's context from one conversation to the next. See why a
small team chose a managed memory service, how Genie loads memory before each turn, and
the results after launching to every user.

### 15. AWS Quick is now available in the South America (São Paulo) Region

- **Publisher:** AWS (`aws-whats-new`)
- **URL:** https://aws.amazon.com/about-aws/whats-new/2026/11/aws-quick-available-in-south-america-sao-paulo-region/
- **Published:** 2026-12-10

You can now use AWS Quick in the South America (São Paulo) Region. In this Region,
business teams now get chat, research, agents, and spaces, alongside the dashboards
already available there. Ask questions across your business data and connected apps,
then turn the answers into documents, presentations, and spreadsheets. You can also run
research with cited sources, build custom agents, and share knowledge, agents, and
dashboards with your team. For example, you can ask Quick to compare this quarter's
spending against plan, pull in context from your email, and draft a summary to share.
Quick connects to your business apps and knowledge bases through built-in connectors and
brings pending approvals into one activity feed. Administrators can manage access and
governance, including encryption with customer managed keys. To learn more, see AWS
Regions in the AWS Quick User Guide and the AWS Quick product page .

### 16. AWS Quick is now available in the Asia Pacific (Mumbai) Region

- **Publisher:** AWS (`aws-whats-new`)
- **URL:** https://aws.amazon.com/about-aws/whats-new/2026/11/aws-quick-asia-pacific-mumbai-region/
- **Published:** 2026-12-10

You can now use AWS Quick in the Asia Pacific (Mumbai) Region. In this Region, business
teams now get chat, research, agents, and spaces, alongside the dashboards already
available there. Ask questions across your business data and connected apps, then turn
the answers into documents, presentations, and spreadsheets. You can also run research
with cited sources, build custom agents, and share knowledge, agents, and dashboards
with your team. For example, you can ask Quick to compare this quarter's spending
against plan, pull in context from your email, and draft a summary to share. Quick
connects to your business apps and knowledge bases through built-in connectors and
brings pending approvals into one activity feed. Administrators can manage access and
governance, including encryption with customer managed keys. To learn more, see AWS
Regions in the AWS Quick User Guide and the AWS Quick product page .&nbsp;

### 17. AWS Quick is now available in the Europe (Paris) Region

- **Publisher:** AWS (`aws-whats-new`)
- **URL:** https://aws.amazon.com/about-aws/whats-new/2026/11/aws-quick-available-europe-paris-region/
- **Published:** 2026-12-10

You can now use AWS Quick in the Europe (Paris) Region. In this Region, business teams
now get chat, research, agents, and spaces, alongside the dashboards already available
there. Ask questions across your business data and connected apps, then turn the answers
into documents, presentations, and spreadsheets. You can also run research with cited
sources, build custom agents, and share knowledge, agents, and dashboards with your
team. For example, you can ask Quick to compare this quarter's spending against plan,
pull in context from your email, and draft a summary to share. Quick connects to your
business apps and knowledge bases through built-in connectors and brings pending
approvals into one activity feed. Administrators can manage access and governance,
including encryption with customer managed keys. To learn more, see AWS Regions in the
AWS Quick User Guide and the AWS Quick product page .

### 18. How Invesco cut Kubernetes troubleshooting from 30 minutes to seconds with Amazon Bedrock AgentCore

- **Publisher:** AWS (`aws-industries-blog`)
- **URL:** https://aws.amazon.com/blogs/industries/how-invesco-cut-kubernetes-troubleshooting-from-30-minutes-to-seconds-with-amazon-bedrock-agentcore/
- **Published:** 2026-12-10

Invesco built a data-sovereign Kubernetes AI assistant on Amazon Bedrock AgentCore that
answers operational questions in under 15 seconds without exposing sensitive cluster
data to the language model. This post shares the production lessons behind running
generative AI safely in a regulated financial services environment.

### 19. The Open Data Behind Nemotron Models

- **Publisher:** Hugging Face (`huggingface-blog`)
- **URL:** https://huggingface.co/blog/nvidia/open-data-behind-nemotron-models
- **Published:** 2026-12-10

(no summary in feed)

### 20. Track agent failures with continuous insights in Amazon Bedrock AgentCore

- **Publisher:** AWS (`aws-ml-blog`)
- **URL:** https://aws.amazon.com/blogs/machine-learning/track-agent-failures-with-continuous-insights-in-amazon-bedrock-agentcore/
- **Published:** 2026-12-10

Continuous insights is a new capability in Amazon Bedrock AgentCore that tracks
recurring agent failures over time. Starting from your first evaluated sessions, it
groups failures into named insights with stable IDs, so you can see which problems recur
and whether a prompt, tool, or model change fixed them.

### 21. AWS Advanced Rust Driver Wrapper is generally available

- **Publisher:** AWS (`aws-whats-new`)
- **URL:** https://aws.amazon.com/about-aws/whats-new/2026/12/aws-rust-driver-wrapper-ga/
- **Published:** 2026-12-10

The Amazon Web Services (AWS) Advanced Rust Driver Wrapper is now generally available
for use with Amazon RDS and Amazon Aurora PostgreSQL and MySQL-compatible databases.
This advanced database driver reduces RDS Blue/Green switchover, Aurora Global database
switchover and database failover times, improving application availability.
Additionally, it supports multiple authentication mechanisms for your database,
including AWS Secrets Manager authentication, and token-based authentication with AWS
Identity and Access Management (IAM). The AWS Advanced Rust Driver Wrapper &nbsp;builds
on top of the community tokio-postgres &nbsp;(PostgreSQL) and SQLx (PostgreSQL and
MySQL) drivers to provide enhanced functionality beyond standard database connectivity.
The wrapper is natively integrated with Aurora and RDS databases, enabling it to monitor
database cluster status and quickly connect to newly promoted writers during unexpected
failures that trigger database failovers. Furthermore, the wrapper preserves the API of
the underlying community driver, so you can adopt it with minimal changes to your
application code. It also includes optional connection pooling through deadpool . The
driver is available as an open-source project under the Apache 2.0 license. Refer to the
instructions on the GitHub &nbsp;repository to get started.

### 22. Amazon SageMaker AI now announces integration with AWS Glue Data Catalog and AWS Context

- **Publisher:** AWS (`aws-ml-blog`)
- **URL:** https://aws.amazon.com/blogs/machine-learning/amazon-sagemaker-ai-now-announces-integration-with-aws-glue-data-catalog-and-aws-context/
- **Published:** 2026-12-10

Amazon SageMaker AI now integrates with AWS Glue Data Catalog and AWS Context. Teams can
discover, govern, and reuse models, feature groups, evaluators, and datasets alongside
their data assets, using the same catalog, permissions, and lineage they already use for
analytics.

### 23. Design least-privilege security profiles in Amazon Connect Customer

- **Publisher:** AWS (`aws-contact-center-blog`)
- **URL:** https://aws.amazon.com/blogs/contact-center/design-least-privilege-security-profiles-in-amazon-connect-customer/
- **Published:** 2026-12-10

Contact center administrators designing security profiles in Amazon Connect Customer
often ask how to enforce multi-factor authentication (MFA) for their agents. For
instances that store users in Amazon Connect Customer, MFA isn’t available. Identity
management is selected when the instance is created and cannot be changed afterward. An
instance that stores its users in Amazon […]

### 24. Enable click-to-dial from third-party CRMs in the Amazon Connect Customer agent workspace

- **Publisher:** AWS (`aws-contact-center-blog`)
- **URL:** https://aws.amazon.com/blogs/contact-center/enable-click-to-dial-from-third-party-crms-in-the-amazon-connect-customer-agent-workspace/
- **Published:** 2026-12-10

Introduction Contact center agents often operate across multiple applications
simultaneously: a CRM or claims portal on one screen and the Amazon Connect Customer
agent workspace on another. When an agent needs to call a customer, the typical workflow
requires copying a phone number from the external system, switching to the agent
workspace, manually entering the […]

### 25. Introducing Security Architect Agent for AWS: An MCP server for AWS SRA alignment

- **Publisher:** AWS (`aws-security-blog`)
- **URL:** https://aws.amazon.com/blogs/security/introducing-security-architect-agent-for-aws-an-mcp-server-for-aws-sra-alignment/
- **Published:** 2026-12-10

Amazon Web Services (AWS) is architected to be a secure global cloud infrastructure on
which to build, migrate, and manage applications and workloads. Built to the exacting
standards of the most security conscious customers around the world, we continually
invest in capabilities that allow customers to achieve and maintain a high level of
security when […]

### 26. Configure MSDTC for Amazon RDS for SQL Server in hybrid architectures using self-managed Active Directory

- **Publisher:** AWS (`aws-database-blog`)
- **URL:** https://aws.amazon.com/blogs/database/configure-msdtc-for-amazon-rds-for-sql-server-in-hybrid-architectures-using-self-managed-active-directory/
- **Published:** 2026-12-10

Learn how to configure Microsoft Distributed Transaction Coordinator (MSDTC) for Amazon
RDS for SQL Server when the application host and the DB instance share one self-managed
Active Directory domain. This post covers the Mutual authentication setting, the
bidirectional DTC network path, and validating that a transaction promotes and rolls
back.

### 27. Converting SQL Server hierarchyid to Aurora PostgreSQL: A migration guide with integrity verification

- **Publisher:** AWS (`aws-database-blog`)
- **URL:** https://aws.amazon.com/blogs/database/converting-sql-server-hierarchyid-to-aurora-postgresql-a-migration-guide-with-integrity-verification/
- **Published:** 2026-12-10

AWS DMS Schema Conversion flags the SQL Server hierarchyid type as a CRITICAL action
item with no PostgreSQL equivalent. This post migrates dbo.uspGetEmployeeManagers to
Amazon Aurora PostgreSQL: derive each node's parent, enforce the hierarchy rules as
constraints, rewrite the procedure as a depth-safe recursive CTE, and verify parity
before cutover.

### 28. Deploy Java apps from source to Elastic Beanstalk Cluster Mode

- **Publisher:** AWS (`aws-compute-blog`)
- **URL:** https://aws.amazon.com/blogs/compute/deploy-java-apps-from-source-to-elastic-beanstalk-cluster-mode/
- **Published:** 2026-12-10

AWS Elastic Beanstalk Cluster Mode takes over the operational work beneath your
applications. In this post, we deploy a Java application to Cluster Mode from source
code and turn on built-in logs, metrics, and traces in Amazon CloudWatch, with the
application code unchanged.

### 29. Configure Holiday Hours of Operation overrides in Amazon Connect Customer

- **Publisher:** AWS (`aws-contact-center-blog`)
- **URL:** https://aws.amazon.com/blogs/contact-center/configure-holiday-hours-of-operation-overrides-in-amazon-connect-customer/
- **Published:** 2026-12-10

Amazon Connect Customer now provides native holiday hours of operation overrides that
replace manual schedule changes for every queue, before every holiday, with automatic
activation and revert. Without this feature: A missed update means callers reach an
unstaffed queue. A missed revert means the center stays closed on a regular business
day. Many organizations built […]

### 30. Accelerate data preparation with the Amazon SageMaker AI optimizer

- **Publisher:** AWS (`aws-ml-blog`)
- **URL:** https://aws.amazon.com/blogs/machine-learning/accelerate-data-preparation-with-the-amazon-sagemaker-ai-optimizer/
- **Published:** 2026-12-10

Amazon SageMaker AI optimizer is an agent-guided experience that takes you from a task
description to training-ready data. This post walks through the data preparation stage:
generating synthetic labeled data, scoring its quality, labeling with confidence,
deduplicating and formatting, then fine-tuning a small model to test the dataset.

### 31. Amazon Neptune announces NeptuneMemory, open source persistent memory for AI agents

- **Publisher:** AWS (`aws-whats-new`)
- **URL:** https://aws.amazon.com/about-aws/whats-new/2026/12/neptunememory-amazon-neptune/
- **Published:** 2026-12-10

Today we are announcing the release of NeptuneMemory, an open source, graph-based memory
system that gives AI agents long-term memory across sessions, teams, and projects. Most
agents start every session from nothing. They repeat mistakes, lose the reasons behind
decisions, and cannot share what they learned. NeptuneMemory keeps that knowledge in a
shared context graph on Amazon Neptune Analytics, so every agent starts with what the
team already knows, without managing memory files and copying them between projects and
tools. NeptuneMemory is a Model Context Protocol (MCP) server that works with Kiro CLI,
Claude Code, Codex, Cursor, and any other MCP-compatible harness, so memory is not tied
to one tool. Several people and several agents can share the same memory, each picking
up where another left off. Every turn is captured and the current project's rules are
added to each prompt, so agents follow team conventions without being reminded. The
graph keeps decisions with their reasoning and evidence, the rules that came from them,
and procedures that agents rate after use, so the best ones rise to the top. Agents
search it by meaning and follow its links to related knowledge.&nbsp;&nbsp;In internal
testing, graph-based retrieval and injection used up to 80 times fewer context tokens
than loading the same knowledge from markdown files. NeptuneMemory runs in your own AWS
account, on a provisioned Neptune Analytics graph for teams with continuous, heavy use,
or on Neptune Graph Sessions for individuals and teams with lighter or occasional use,
which scale to zero when idle. It is available on GitHub under the Apache 2.0
license;&nbsp;you pay only for the Neptune Analytics resources it uses." To get started,
ask your coding agent: "Set up NeptuneMemory for me using the NeptuneMemory get-started
skill ." The skill chooses the right graph type for you or your team and connects your
agents to it.

### 32. Accurate, robust transcription for real-world audio

- **Publisher:** Google DeepMind (`google-deepmind-blog`)
- **URL:** https://deepmind.google/blog/accurate-robust-transcription-for-real-world-audio/
- **Published:** 2026-12-10

(no summary in feed)

### 33. Faster Unreal Engine servers on AWS Graviton with Amazon GameLift Servers

- **Publisher:** AWS (`aws-gametech-blog`)
- **URL:** https://aws.amazon.com/blogs/gametech/faster-unreal-engine-servers-on-aws-graviton-with-amazon-gamelift-servers/
- **Published:** 2026-12-10

Unreal Engine dedicated servers built with default settings leave AWS Graviton
performance unused. This post takes a UE5 server from a stock compile to a tuned Arm64
build with ThinLTO and PGO, benchmarks each step under load, and runs it on Amazon
GameLift Servers, completing up to 43% more server frames than stock.

### 34. From approval to enforcement: How Hyland and AWS built AI agent governance with AgentCore

- **Publisher:** AWS (`aws-ml-blog`)
- **URL:** https://aws.amazon.com/blogs/machine-learning/from-approval-to-enforcement-how-hyland-and-aws-built-ai-agent-governance-with-agentcore/
- **Published:** 2026-12-10

Hyland and AWS built and tested a prototype on Amazon Bedrock AgentCore that gives each
AI agent version a signed, committee-approved passport and checks it on every call. See
what a passport is, how a call passes two governance checkpoints, and how to pause or
revoke one agent version without stopping the others.

### 35. How to Evaluate Autonomous Vehicle Behavior and Safety Performance with NVIDIA Halos SAFE

- **Publisher:** NVIDIA (`nvidia-developer-blog`)
- **URL:** https://developer.nvidia.com/blog/how-to-evaluate-autonomous-vehicle-behavior-and-safety-performance-with-nvidia-halos-safe/
- **Published:** 2026-12-10

Safety validation of autonomous vehicles (AVs) requires coverage of a wide range of
driving scenarios, including rare, high-risk interactions. The volume of...

### 36. What's new with Cortex Framework: Build Gemini agents faster with ERP, CRM and edge data

- **Publisher:** Google Cloud (`google-cloud-blog`)
- **URL:** https://cloud.google.com/blog/products/data-analytics/whats-new-with-cortex-framework-ground-gemini-agents-faster/
- **Published:** 2026-12-10

Enterprises running core operations on SAP need cross-domain AI agents that can
anticipate supply disruptions, optimize working capital, and resolve customer service
issues before they escalate. Today, to accelerate this transition, we are announcing
Google Cloud Cortex Framework 7.1 and opening applications to join the preview program
for our new Operational Data Engine (ODE) solution. Together, these solution
accelerators address one of enterprise AI’s hardest hurdles: data fragmentation. Agents
are only as capable as the data and business context grounding them, yet that context
remains fragmented. Transactional records live in SAP ERP. Customer pipelines sit in
CRMs like Salesforce. High-frequency operational telemetry streams from factory and
warehouse sensors at the physical edge. Integrating these systems, translating raw
schemas, and exposing governed metrics to agents often takes months of custom data
engineering. This is where Google Cloud Cortex Framework and our data engines come in,
offering a complete development toolkit, orchestration framework, and ready-to-deploy
solution content to accelerate your Agentic Data Cloud journey. Instead of building
business and industry agents from scratch, Cortex Framework provides pre-configured data
products across SAP and CRM systems like Salesforce, developer tools like the agentic
data product builder , and serverless orchestration in BigQuery and Knowledge Catalog.
Paired with specialized industry data engines like Manufacturing Data Engine (MDE) and
the new Operational Data Engine (ODE), this foundation compresses the journey from raw
enterprise systems into governed agents built with Gemini that move business from
reactive analysis to proactive execution. From data products to enterprise agents
Building a data foundation is only step one. The real value comes when business users,
supported by agents, can make trusted business decisions and take action at speed and
scale. Cortex Framework turns data into context-rich, ready-to-use agents built with
Gemini and provides: Automated Knowledge Catalog registration : A single CLI command
registers deployed data products directly in Knowledge Catalog and attaches business
descriptions, domain ownership and standardized governance labels for agent discovery
and governance. Cortex Framework data products automatically registered in Knowledge
Catalog, enabling data teams and stewards to discover, govern and query trusted
enterprise assets in natural language using Knowledge Studio . Prebuilt and configurable
BigQuery conversational data agents : To help teams get started immediately, Cortex
Framework 7.1 includes BigQuery conversational data agent templates for financial
analysis , sales performance and revenue forecast, and inbound logistics risk , built on
top of Cortex Framework's context-rich data products and embedded business logic. Data
teams can also build and synchronize custom BigQuery conversational data agents faster
using the available agentic skills, and fine-tune them with custom instructions and
verified SQL queries that are validated before deployment. Prebuilt BigQuery data agents
provisioned with Cortex Framework semantic models, enabling data and business teams to
query complex enterprise metrics using natural language backed by validated SQL. Native
publishing to Gemini for your business : Once provisioned, BigQuery conversational data
agents can be automatically registered in Gemini where business users can discover them
and @mention them directly in conversations. Every query runs under the end user's
identity with BigQuery row- and column-level security enforced. Cortex Framework data
agents available natively in Gemini for your business, allowing business users in
finance, sales and supply chain to @mention data agents directly in conversations to
surface governed insights without leaving their daily workflow. Unifying enterprise data
Enterprise workflows rarely stop at a single system boundary. An order de

### 37. Dataflow in 2026: Scaling AI inference, resilient streaming, and open lakehouse workloads

- **Publisher:** Google Cloud (`google-cloud-blog`)
- **URL:** https://cloud.google.com/blog/products/data-analytics/dataflow-in-2026-new-ai-streaming-compute-and-lakehouse-tools/
- **Published:** 2026-12-10

As enterprises scale real-time analytics, AI, and agentic workflows, a serverless
platform makes building and operating data pipelines easier and more efficient. Dataflow
is a critical component of Google Cloud's data and AI stack, enabling teams to run
unified batch and streaming pipelines at massive scale. In 2026, we delivered a wave of
capabilities across Dataflow that enable you to address your top production challenges,
from running 70B+ parameter models and event-driven agents to strengthening streaming
resilience, compute flexibility, and open lakehouse ingestion. Scale AI inference and
agentic workflows with greater efficiency Scaling AI preparation, inference, and agentic
workloads requires specialized accelerators, smart resource utilization, and streamlined
tooling. This year, we expanded Dataflow's AI stack to give you more inference power,
better compute efficiency, and native agent integrations. NVIDIA RTX PRO 6000 Blackwell
GPUs and RunInference enhancements: We added support for G4 VMs powered by NVIDIA RTX
PRO 6000 Blackwell GPUs , bringing 96 GB of GPU memory and 1.6 TB/s of bandwidth to run
local inference with 70B+ parameter models right within your Dataflow job. Pair our
impressive GPU lineup with RunInference enhancements, including vLLM Model Manager
support for exact model replica control and continuous batching. Pause/Resume for batch
jobs: Multi-day AI data-preparation and batch jobs previously had to restart from
scratch on failure. With Pause/Resume for Dataflow batch jobs , you can preserve job
state, resolve downstream issues, and resume batch jobs without losing completed work.
You can also dynamically pause lower-priority batch jobs to reallocate GPUs and TPUs to
urgent feature engineering and inference workloads. Event-driven agents with ADK: You
can now embed Agent Development Kit (ADK) agents directly inside Dataflow jobs to enable
novel and compelling use cases. For example, lightweight CPU models can pre-filter high-
volume events and route only complex cases to LLM agents for further processing and
action. Agentic pipeline development and operations with Data Agent Kit : Dataflow is
now integrated into Google Cloud Data Agent Kit , equipping coding agents across
Antigravity, VS Code, Claude Code, and Codex with Dataflow skills to author, optimize,
and troubleshoot pipelines directly from your IDE or terminal (alongside the new
Dataflow remote MCP server for inspecting live jobs). Build resilient, intent-driven,
and observable streaming pipelines As streaming pipelines power more mission-critical
applications, teams benefit from built-in fault tolerance, predictable latency during
surges, and faster debugging. We introduced major updates to Dataflow’s Streaming Engine
to simplify operations and optimize streaming costs. Streaming high availability
(Preview) and declarative updates: Protecting critical streams from zonal outages
previously required duplicate active-active pipelines. We’ve made things easier with
streaming high availability , which replicates backend state across zones to
automatically fail over from single-zone failures without losing committed work.
Deployments are simpler too, with automated stop-and-replace, same-name parallel
updates, and template upsert options that eliminate the manual toil of building and
managing custom scripts. Eager watermark advancement: Delayed bursts from reconnecting
devices or upstream partitions can stall watermarks and downstream outputs. We’ve
addressed this by launching eager watermark advancement , which decouples late records
from watermark progress so windowed results and timers fire on schedule while late data
processes concurrently. Intent-based autoscaling with schedules and latency tiers:
Reactive scaling can lag behind known traffic spikes or leave excess workers running
off-peak. To enable proactive scaling, we launched autoscaling schedules so you can
apply recurring parameter overrides ahead of peak windows. In addition, latency

### 38. Build and query Looker from Antigravity

- **Publisher:** Google Cloud (`google-cloud-blog`)
- **URL:** https://cloud.google.com/blog/products/business-intelligence/build-and-query-looker-from-antigravity-with-new-plugin/
- **Published:** 2026-12-10

Many data teams want to use AI agents to answer business questions, build dashboards,
and maintain LookML projects. Without a connection to Looker's semantic layer, an agent
has to guess table schemas and write raw SQL directly against the warehouse. That
approach bypasses governed LookML metrics, joins, and row-level access controls. Two
prompts asking for the same metric can easily return two different numbers. Connecting
an agent to Looker solved the governance problem, but setting it up on every user’s
machine was still too much work. Previously, wiring an agent to Looker required four
separate manual steps: Download and run a local MCP server binary on your machine.
Configure Looker credentials (often a static API Client ID and Client Secret) in local
configuration files. Clone the looker-skills repository and register the skill paths in
your local agent configuration. Keep the local binary and skill files updated by hand as
new tools and skills shipped. The Looker plugin is now generally available in the
Antigravity Marketplace. With a single install, the plugin connects Antigravity to your
managed Looker MCP server over browser-based OAuth and loads specialized Looker skills
from the open-source looker-skills repository. Zero-binary setup with managed MCP and
OAuth The Looker plugin removes the overhead of local setup and credential management by
combining three capabilities across Looker and Antigravity. First, Looker-hosted
instances now provide a managed MCP server endpoint at https://&lt;your-looker-
domain&gt;/mcp. Because the MCP server runs directly on the Looker instance over HTTPS,
there is no local server binary to install and maintain on your laptop. Second, the
plugin uses browser-based OAuth instead of static API keys. Users authenticate in the
browser with their own Looker credentials, and every query or LookML operation executes
under their existing Looker roles and permissions. Third, the plugin bundles the MCP-
compatible skills from the open-source looker-skills repository with the MCP server
configuration. An MCP tool schema tells the agent what parameters an API call accepts,
e.g., query or update_project_file. The bundled skills teach the agent how to use those
tools together: how to structure LookML views and explores, when to use refinements
instead of extending a view, how to validate a model in dev mode before you commit and
deploy changes in Looker, and how to diagnose slow queries. What you can do with the
Looker plugin Once the plugin is enabled and authenticated against your Looker instance,
Antigravity combines Looker MCP server tools with bundled domain skills to handle five
core workflows: Explore governed data by discovering models, explores, dimensions,
measures, filters, and parameters, then querying the semantic model instead of writing
unvalidated SQL. Run and build user-defined content by executing saved Looks, creating
new Looks, and assembling or updating dashboards and dashboard filters. Author and
validate LookML by switching into development mode, inspecting and editing project
files, validating models, and running LookML data tests. Tune query and LookML
performance using the bundled looker-performance-optimizer skill to audit slow explores,
join relationships, caching policies, datagroups, and persistent derived tables (PDTs).
Check instance health by running built-in MCP diagnostics for pulse checks, usage
analysis, and unused content cleanup. For example, you can ask Antigravity: "List the
models and explores available in my Looker instance, then show monthly revenue by region
for the last two quarters." "Switch to dev mode, add a gross margin measure to the
orders view, and validate the LookML project before I commit." "Review why the executive
sales dashboard is slow and suggest caching datagroup or PDT updates for the underlying
explore." Configure OAuth and install the plugin Connecting your Looker instance to
Antigravity takes three steps: two one-time tasks by a Looker

### 39. Securing the agentic era against complex threats

- **Publisher:** Google Cloud (`google-cloud-blog`)
- **URL:** https://cloud.google.com/blog/topics/public-sector/securing-the-agentic-era-against-complex-threats/
- **Published:** 2026-12-10

Across government and education, leaders are putting agentic capabilities to work in
practical ways: streamlining services, clearing longstanding data backlogs, improving
healthcare delivery, supporting better student outcomes, and so much more. As agencies
move from experimentation to real-world deployment, the pace and scale of what
technology can accomplish is expanding quickly. That momentum raises the stakes for how
these systems are protected. Too often treated as a final hurdle or an afterthought,
security has to be built in from the start. In the agentic era, a strong security
foundation is what allows public sector organizations to protect public trust and pursue
ambitious missions and moonshots with confidence. The agentic threat landscape: When
exploits move at machine speed Over almost three decades in cybersecurity, I’ve seen
dramatic shifts in the security and threat landscape. This era we’re in now is uniquely
challenging. Adversaries are accelerating intrusions which threaten critical
infrastructure, national security, and public trust. Our recent research conducted with
theCUBE and ECI Research reveals a critical operational divide across the public sector:
Only 12% of public sector organizations have successfully deployed autonomous threat
detection and response capabilities. This 88% readiness gap leaves public sector
organizations exposed to rapid exploitation, a risk made clear by Google Threat
Intelligence Group’s (GTIG) latest update. According to GTIG, threat actors have crossed
a critical threshold by leveraging autonomous agents to discover vulnerabilities and
launch exploits with no human in the loop. As threat cycles compress to mere minutes,
security leaders have to adapt. When speaking with public sector CISOs and security
executives, their concerns consistently distill into two immediate requirements:
Quantifying real-time exposure: Understanding exact organizational vulnerability posture
across hybrid and multi-cloud environments, right now. Architecting forward defense:
Formulating an adaptive, long-term security strategy that neutralizes automated
intrusions before mission impact occurs. Defenders have a distinct advantage Closing
this gap requires a fundamental architectural pivot. For organizations incorporating
agentic capabilities directly into their defense postures, the operational balance tilts
back to the defender. An agentic security architecture establishes a defender’s
advantage by providing: Continuous, non-stop protection: Proactive system monitoring
that never sleeps. Autonomous exposure discovery: Identifying configurations and
exploitable paths before adversaries spot them. Closed-loop remediation: Repairing
exposures and patching vulnerabilities at the same speed agents discover them. The
defenders' advantage: organizational context for stronger protection The Google
advantage Google delivers built-in security capabilities, supports compliance and
rigorous governance required to satisfy strict public sector standards. Our unified
defense ecosystem equips organizations with market-leading capabilities purpose built
for the public sector and designed for the agentic era. This secure foundation is what
makes the transition to an agentic future possible. By combining secure-by-design
infrastructure, autonomous threat hunting, and battle-tested frontline intelligence,
public sector agencies can confidently protect critical missions while pushing the
boundaries of innovation. Where mission meets moonshot Now is the time to strengthen our
defenses, empower our workforce, and fortify vital public sector missions and moonshots.
Work with us to build your security foundation for the agentic era. Schedule a 1:1
consultation with a Google team member or reach us at geminiforgov@google.com. We also
invite you to explore our on-demand session library from the 2026 Google Public Sector
Summit where you can see powerful examples of Google technology in action.

### 40. Securing the agentic supply chain with VirusTotal and Wiz

- **Publisher:** Google Cloud (`google-cloud-blog`)
- **URL:** https://cloud.google.com/blog/products/identity-security/securing-the-ai-supply-chain-with-virustotal-and-wiz/
- **Published:** 2026-12-10

As agents perform more autonomous tasks, their instructions and skills can create an
unmonitored blind spot in software supply chains. These natural language instructions
may look clean, but they can still harbor hidden, malicious behaviors. Traditional
security tools scan code for known malware signatures, but they struggle to catch
cognitive threats such as prompt injection, credential theft, and unauthorized system
access. To detect malicious intent hidden inside agent skills, we’re introducing
VirusTotal Skills Scan, the first of several security scanners included in Google Threat
Intelligence and Wiz. Enabling secure agent behavior with VirusTotal VirusTotal Skills
Scan is a threat analysis engine that combines fast threat intelligence screening with
multi-model semantic reasoning. Powered by Gemini models and safety classifiers and
available to all Google Threat Intelligence and Wiz customers now, the scanner can
identify harmful agent skills and quickly deliver security verdicts. For Google Threat
Intelligence and VirusTotal users, Skills Scan works like other analyzers in the
platform: Upload a skill file or package to VirusTotal to automatically trigger
analysis. Results will surface directly in the platform interface and through the API.
Teams can then embed cognitive security checks natively into their agent validation
suites. To help make your multi-cloud environments more secure, we’ve added VirusTotal
Skills Scan findings to the Wiz Security Graph. By extending Wiz AI Security Posture
Management (AI-SPM) and supply chain visibility across code repositories, cloud
workloads, and workstations security teams can pinpoint and remediate high-risk
combinations of malicious skills. For Wiz customers, the integration is agentless and
automatic. Threat intelligence from Google automatically enriches the Wiz Security Graph
without requiring additional scanning. Securing autonomous technology adoption The
visibility that Skills Scan offers can change how you adopt autonomous technology.
Instead of slowing down daily workflows with manual security reviews, users across the
enterprise can quickly validate and adopt third-party agent skills. When a skill
introduces risky behaviors or unexpected external calls, security teams will receive
clear, contextual alerts directly in their console. Allowing employees to work and
innovate quickly while ensuring that threat defenses remain active can help provide a
crucial and too-often missing piece of the puzzle to secure AI adoption. Because
findings appear alongside existing infrastructure context in the Wiz Security Graph,
teams can prioritize remediating malicious skills based on real exposure paths. Analysts
can immediately see when a flagged skill belongs to an externally exposed agent, has
high identity permissions, and has access to sensitive data. By mapping these
relationships across the broader environment, defenders can accurately assess the
potential blast radius of an agent's actions. Incident response shifts from reactive
cleanup to proactive risk reduction, allowing teams to isolate exposed workloads,
restrict risky permissions, and enforce guardrails before a single workflow is
compromised. Designed to scale across enterprise pipelines, the integration can help
businesses protect proprietary data, defend sensitive credentials, and maintain
operational stability by stopping malicious skills before deployment. By doing so,
businesses can protect all of these while continuing to innovate without interruption .
Put your agent skills to the test Reducing blind spots starts with validating agent
skills before deployment. Wiz customers can start auditing cloud workloads, and
workstations for malicious agent skills in the Wiz Security Graph today. VirusTotal and
Google Threat Intelligence users can scan skill packages directly with Skills Scan
through the platform interface or API .

### 41. What’s new with Google Data Cloud

- **Publisher:** Google Cloud (`google-cloud-blog`)
- **URL:** https://cloud.google.com/blog/products/data-analytics/whats-new-with-google-data-cloud/
- **Published:** 2026-12-10

December 7 - December 11 Automating CI/CD and AgentOps for BigQuery data agents : A new
AgentOps blueprint shows how to bring DevOps rigor to no-code BigQuery data agents built
with Conversational Analytics (GA). Teams can export published agent configurations via
the Conversational Analytics API, version them in Git, automate environment promotion
with Cloud Build, and register deployed agents in Agent Registry for multi-agent
discovery. Read the AgentOps guide . Myralis accelerates AI innovation on BigQuery and
Cortex Framework 7 : Brazilian pharmaceutical leader Myralis unified fragmented SAP and
commercial sales data in BigQuery using Cortex Framework 7 and Gemini. Supply chain
teams cut information processing from one week to a day, field sales AI agents lifted
new product sales by 1%, and dynamic data products simulate tax-reform scenarios outside
SAP. Read the Myralis story . Terrapinn scales AI to 400+ staff and saves £100,000+
annually with Looker and BigQuery : Global B2B events leader Terrapinn replaced static
legacy BI tools with Looker and BigQuery, saving £100,000+ annually while eliminating
per-seat licensing barriers. Paired with Gemini across Google Workspace, Terrapinn
governs Salesforce lead data in BigQuery, enables conversational analytics in Looker,
and delivers ready-made AI workflows to 400+ global colleagues. Read the Terrapinn case
study . Conversational Analytics expands to Bigtable and Firestore in Public Preview :
Conversational Analytics is now in Public Preview for Bigtable and Firestore Enterprise,
bringing natural-language querying with strict read-only safety and ephemeral processing
to non-relational databases. Teams can generate verified GoogleSQL or MongoDB Query
Language (MQL) queries from prompts and connect AI agents through fully managed remote
Model Context Protocol (MCP) endpoints. Read the announcement blog . AlloyDB ScaNN index
automates vector compression to shrink memory footprints : AlloyDB for PostgreSQL helps
you avoid external preprocessing pipelines and cut vector index memory footprints, while
scaling past 10 billion vectors at low latency. Read the technical blog . How Airwallex
ships real-time AI fraud models with Zipline AI and Bigtable : Global financial platform
Airwallex runs real-time fraud and risk models using Zipline AI and Bigtable. By pre-
calculating live and historical transaction summaries into time-bucketed tiles in
Bigtable, Airwallex avoids slow raw-data processing and serves 99% of global lookups in
roughly 8 to 12 ms. Read the Airwallex story . November 30 - December 4 Fine-Grained
Access Control (FGAC) for Apache Iceberg tables managed by the Lakehouse runtime catalog
in general availability : Bring robust Row-Level and Column-Level Security—including
Dynamic Data Masking—directly to the BigQuery engine. This helps you secure sensitive
data in-place without file duplication, while automatically restricting direct raw-file
storage bypass for external engines. Read the documentation . BigQuery document
intelligence functions reach general availability : Two native document intelligence
functions are now generally available in BigQuery: AI.PARSE_DOCUMENT and
AI.CHUNK_DOCUMENT . You can parse complex PDFs with layout awareness into JSON with
structured tables and bounding boxes, split text into semantically coherent chunks, and
combine them with AI.EMBED and AI.SEARCH to join unstructured documents with structured
tables in standard SQL. Read the announcement blog . BigQuery AI.AGG adds custom
structured outputs in general availability : BigQuery AI.AGG() is now generally
available with custom structured output support via output_schema and token-based cost
management controls. Instead of returning only paragraph summaries, you can aggregate
millions of rows of feedback, support tickets, or logs into typed text, numeric,
boolean, and list fields ready for downstream SQL joins and BI dashboards. Read the
announcement blog . BigQuery AI Index enters preview for

### 42. How to choose the right architecture for your AI agents

- **Publisher:** Google Cloud (`google-cloud-blog`)
- **URL:** https://cloud.google.com/blog/topics/ai-infrastructure/choose-the-right-topology-for-ai-agents/
- **Published:** 2026-12-10

For almost every team, moving AI agents from prototypes to production workloads exposes
the same operational headaches: You need repeatable environments with the right repos
and tools ready to go. You need a way to run untrusted code without putting sensitive
API keys inside the sandbox, as well as guardrails so unattended loops cannot burn
through tokens or spend budgets. Finally, you need an independent way to verify that an
agent actually finished the job. Solving those problems starts with how you place an
agent's reasoning loop relative to the sandbox executing its tools, and how multiple
agents hand off work across trust boundaries. Teams leveraging Google’s open
infrastructure for autonomous agents , such as Agent Substrate and Agent Executor (AX) ,
can build a single secure and performant Kubernetes platform that supports all their
different agentic use cases. In this blog post, we look at the various patterns you can
use, and the pros and cons of each for various workloads, and how to begin implementing
them using Agent Substrate and AX. The agent’s “brains” and “hands” Every agent has two
parts. The brain is the reasoning loop and planner that calls a model and picks the next
step. The hands are the sandboxes — such as gVisor or microVM-backed containers —
holding the shell, repository files, compilers, and tools needed to execute work and
return results. Where you run the brain relative to the hands shapes how you protect
credentials and the reasoning loop, how many sandboxes a single agent can drive, and how
you pause idle work to save compute. In practice, production workloads on Google
Kubernetes Engine (GKE) use one of three topologies: Co-located. The brain and hands run
together inside one sandbox. Decoupled. The brain runs outside the sandbox and drives
one or more isolated sandboxes for tool execution. Multi-agent. Separate brains with
distinct permissions pass work and workspace state across trust boundaries. The first
two topologies cover single-agent execution. The third covers multi-agent workflows
where one agent should not hold every permission, such as a coding agent handing off its
changes to an independent verifier. Let’s take a look at each of these topologies. Co-
located: brain and hands in one sandbox In the co-located topology, the reasoning loop
and tools run together inside one stateful sandbox, attached to a prepared workspace
that holds the necessary context and dependencies. One sandbox maps to one agent. This
approach brings three clear benefits. First, it keeps latency low for tool-heavy
workloads. A coding agent that runs thousands of file reads, searches, and builds per
turn talks to the local filesystem rather than paying a network round-trip on every
step. Second, it simplifies packaging and onboarding. Teams can run an existing CLI
agent harness as a single container image without splitting its loop from its tools, and
start from a pre-warmed workspace snapshot so every run gets the same repo and
dependencies in seconds. Third, it fits private VPC or air-gapped clusters cleanly
because both reasoning and execution stay inside one network perimeter. Choosing the co-
located topology doesn't necessarily mean compromising on security or wasting compute.
Many teams keep sensitive credentials outside the sandbox by injecting model API keys
and tokens at the egress gateway on approved outbound HTTPS calls. Agent Substrate and
AX support this natively by verifying each sandbox's cryptographic workload identity
outside the container, keeping raw secrets out of container environment variables and
filesystems. Using Agent Substrate's checkpoint and suspend primitives, you can persist
an idle sandbox's workspace state to storage, release its compute, and restore it when
work resumes. Decoupled: brain outside the sandbox In the decoupled topology, the
reasoning loop runs outside the tool sandbox in a separate trusted boundary, and one
brain can drive one or more isolated sandboxes from the same p

### 43. How to make your agentic workloads in BigQuery cost-effective with fluid scaling

- **Publisher:** Google Cloud (`google-cloud-blog`)
- **URL:** https://cloud.google.com/blog/products/data-analytics/bigquery-fluid-scaling/
- **Published:** 2026-12-10

From day one, we built BigQuery to deliver serverless analytics that scales from a
single query on a few megabytes of data to multi-petabyte enterprise workloads with
thousands of users, without re-architecting your platform, sizing clusters, or managing
underlying infrastructure. BigQuery fluid scaling, announced earlier this year , makes
that vision possible in the agentic era. As organizations go from experimenting with AI
to taking it into production, they are using BigQuery to serve a fundamentally new class
of highly dynamic, agentic workloads. Think about how an autonomous AI agent works
compared to a traditional dashboard. A dashboard runs a fixed set of SQL queries on a
predictable schedule. An agent, in contrast, operates like an investigator at machine
speed: It queries multiple disparate datasets to formulate initial hypotheses, fires off
parallel queries to validate the promising ones, pulls granular context to surface the
relevant insights, and immediately takes the right action. But instead of steady,
predictable traffic, these agentic workflows generate sudden, intense waves of queries
that demand massive parallel compute for a few seconds, pause while the model reasons,
and burst again. Serving this dynamic loop requires elasticity, low latency, and high
concurrency at agent scale, scaling up in milliseconds so agents don’t stall, and
scaling down the exact second the query finishes so you don’t pay for idle time between
reasoning steps. In traditional virtual-warehouse architectures, standing up compute
takes time because virtual machines must boot and warm up local storage caches. That
startup lag forces organizations to keep clusters running long after a query finishes,
just in case another query arrives. BigQuery avoids VM cold starts by running on Google
Cloud’s massive, multi-tenant infrastructure, where compute (Dremel), high-speed
distributed memory (Shuffle), and exabyte-scale storage (Colossus) are completely
decoupled, so it does not suffer from VM cold starts. “With BigQuery’s per-second fluid
scaling and native workload governance, we reduced net daily compute spend by ~44% and
daily slot-hours by ~32% right out of the gate — while protecting SLAs across millions
of daily jobs.” - Facundo Cabrera , Sr. Technical Leader, Mercado Libre We built
BigQuery fluid scaling to solve this challenge, enabling you to execute highly variable
workloads with an autoscaling model that does not require a cost-and-performance trade-
off. Fluid scaling in BigQuery enables true per-second billing, offering up to 34% cost
savings for autoscaling workloads and is available across Standard, Enterprise and
Enterprise Plus BigQuery Editions. With its near-instant slot provisioning and no
minimum billing duration or cooldown charges, you pay only for the compute your agents
use. Why traditional autoscaling breaks under agentic workloads Scaling events in
BigQuery are historically tied to a 60-second minimum billing duration, while other
cloud data platforms often enforce minimum billing floors or auto-suspend windows
ranging from 60 seconds to several minutes. While that’s much more flexible than legacy
on-premises hardware, it creates idle capacity as workloads become faster and more
dynamic, and concurrency demands increase across analysts, applications and AI agents.
Platform teams trying to serve a mix of agentic workloads consistently run into three
roadblocks: Idle windows during interactive exploration: Across cloud data platforms,1
to 5-minute minimums work well for predictable dashboards and batch pipelines where
continuous traffic keeps compute busy. Agentic workloads break that pattern: For
example, an agent can burst to 2,000 slots, finish in 6 seconds, and leave the
reservation idle while it reasons or calls external tools. When no other query arrives
in that window, those remaining seconds go unused, adding up across sporadic daily runs.
Contention across agents, humans, and pipelines : To avoid paying repeate

### 44. Transform data lakes in place with Amazon Redshift and Apache Iceberg v3

- **Publisher:** AWS (`aws-big-data-blog`)
- **URL:** https://aws.amazon.com/blogs/big-data/transform-data-lakes-in-place-with-amazon-redshift-and-apache-iceberg-v3/
- **Published:** 2026-12-10

Amazon Redshift now supports Apache Iceberg v3, so you can evolve, track, and update
open data lake tables in place with SQL. This post walks through default column values,
row lineage, and deletion vectors, and shows how to read the same tables from engines
such as Apache Spark on Amazon EMR.

### 45. Deltatre implements IAB Open Measurement with AWS Elemental MediaTailor and Datazoom client SDK enhancing ad measurement for server-side ad insertion

- **Publisher:** AWS (`aws-media-blog`)
- **URL:** https://aws.amazon.com/blogs/media/deltatre-implements-iab-open-measurement-with-aws-elemental-mediatailor-and-datazoom-client-sdk-enhancing-ad-measurement-for-server-side-ad-insertion/
- **Published:** 2026-12-10

Server-side ad insertion hides the ad creative from the player, which breaks traditional
viewability measurement. Learn how Deltatre's VESPER platform combines AWS Elemental
MediaTailor with Datazoom's collector SDK to deliver IAB-certified Open Measurement ad
metrics, without each streaming provider pursuing its own certification.

### 46. A decade of Amazon Redshift at Flutter UKI

- **Publisher:** AWS (`aws-big-data-blog`)
- **URL:** https://aws.amazon.com/blogs/big-data/a-decade-of-amazon-redshift-at-flutter-uki/
- **Published:** 2026-12-10

Flutter UKI has run Amazon Redshift for more than a decade. See how the team moved from
a single DC1 cluster through RA3 and data sharing to Graviton RG and Amazon Redshift
Serverless, benchmarking every major change against replayed production workloads and
reversing decisions when the data changed.

### 47. How GUESS builds shoppable looks with Amazon Bedrock

- **Publisher:** AWS (`aws-ml-blog`)
- **URL:** https://aws.amazon.com/blogs/machine-learning/how-guess-builds-shoppable-looks-with-amazon-bedrock/
- **Published:** 2026-12-10

GUESS built a virtual styling assistant on Amazon Bedrock that turns open-ended requests
like "a date night outfit that sparkles" into complete, shoppable looks from its live
catalog. This post describes the architecture: an inspectable JSON search plan, hybrid
retrieval with progressive fallback, and validation of the selected products.

### 48. Genie Code CLI is Generally Available: A local coding agent for data and AI

- **Publisher:** Databricks (`databricks-blog`)
- **URL:** https://www.databricks.com/blog/genie-code-cli-generally-available-local-coding-agent-data-and-ai
- **Published:** 2026-12-10

We are excited to announce that&nbsp;Genie Code CLI is now generally available. All
Databricks...

### 49. Make smarter media investments with Automotive Customer Intelligence in AWS Quick

- **Publisher:** AWS (`aws-industries-blog`)
- **URL:** https://aws.amazon.com/blogs/industries/make-smarter-media-investments-with-automotive-customer-intelligence-in-aws-quick/
- **Published:** 2026-12-10

Automotive Customer Intelligence is available in preview in AWS Quick. Preview features
are subject to change. Automotive marketers invest heavily in media each year to bring
buyers into showrooms. Yet when a CMO asks a question, like “Which campaigns sold cars
last quarter?” the answer is hard to find. Media and CRM data sit with […]

### 50. Prepare for FedRAMP 20x Class A Certification with your GovRAMP assessment on AWS

- **Publisher:** AWS (`aws-public-sector-blog`)
- **URL:** https://aws.amazon.com/blogs/publicsector/prepare-for-fedramp-20x-class-a-certification-with-your-govramp-assessment-on-aws/
- **Published:** 2026-12-10

If you hold or are pursuing GovRAMP Authorized status, FedRAMP 20x Class A Certification
now recognizes GovRAMP as an approved alternative security framework. This post covers
what changed, which FedRAMP-specific requirements remain, and how AWS services can help
you produce evidence and build an automated pipeline for your Class A package.

### 51. Training the next Olmo with Google Cloud TPUs

- **Publisher:** Hugging Face (`huggingface-blog`)
- **URL:** https://huggingface.co/blog/allenai/google-cloud-neurips
- **Published:** 2026-12-10

(no summary in feed)

### 52. Genie for Financial Services brings proven AI to banks, insurers and capital markets firms, grounded in their own governed data.

- **Publisher:** Databricks (`databricks-blog`)
- **URL:** https://www.databricks.com/blog/genie-for-financial-services
- **Published:** 2026-12-10

Today we're launching Genie for Financial Services, the first offering in Genie for...

### 53. Investing in San Francisco

- **Publisher:** OpenAI (`openai-blog`)
- **URL:** https://openai.com/index/investing-in-san-francisco-housing
- **Published:** 2026-12-10

OpenAI is committing up to $100 million in loans to the Housing Accelerator Fund. The
goal is to help stalled housing projects in San Francisco break ground.

### 54. Honoring human rights defenders

- **Publisher:** OpenAI (`openai-blog`)
- **URL:** https://openai.com/index/honoring-human-rights-defenders
- **Published:** 2026-12-10

On Human Rights Day, OpenAI shares resources for human rights defenders who use AI.
Learn how to secure your account, manage data, and report concerns.

### 55. AlphaFold Kinome: Mapping the internal wiring of the cell

- **Publisher:** Google DeepMind (`google-deepmind-blog`)
- **URL:** https://deepmind.google/blog/alphafold-kinome-mapping-the-internal-wiring-of-the-cell/
- **Published:** 2026-12-10

AlphaFold Kinome uses 3D protein structure to map how cells send signals across six
species.

### 56. Additional privacy information for Australian users

- **Publisher:** OpenAI (`openai-blog`)
- **URL:** https://openai.com/policies/au-privacy-information
- **Published:** 2026-12-10

Learn what personal information OpenAI’s computer programs may use to manage accounts
and personalise services for Australian users.

### 57. Surface and govern cloud secrets with Unity Catalog

- **Publisher:** Databricks (`databricks-blog`)
- **URL:** https://www.databricks.com/blog/surface-and-govern-cloud-secrets-unity-catalog
- **Published:** 2026-12-10

Most teams manage secrets across applications and services in a cloud secret manager.
Until now...

### 58. From Edge Appliances to Fileless Windows Residency: PLUME CASTLE Deploys FLASHHILL Bootkit and COLDSTART Memory-Only Framework

- **Publisher:** Google Cloud (`google-cloud-blog`)
- **URL:** https://cloud.google.com/blog/topics/threat-intelligence/from-edge-appliances-to-fileless-windows-residency-plume-castle-deploys-flashhill-bootkit-and-coldstart-memory-only-framework/
- **Published:** 2026-12-10

Written by: Chris Eastwood, Jayson Frost, John Palmisano, Mike Hunhoff, Mike Stokkel,
Nicole JeNaye, Paul Tarter, Tufail Ahmed Introduction Between July 2025 and July 2026,
Google Threat Intelligence Group (GTIG) and Mandiant Consulting investigated multiple
months-long intrusions conducted by a suspected People’s Republic of China (PRC)-nexus
cyber espionage cluster PLUME CASTLE (formerly tracked as UNC6851). These operations
showcase some of the most technically disciplined, low-footprint espionage tradecraft
GTIG has observed from a PRC-nexus actor. In addition to exploiting a zero-day
vulnerability, PLUME CASTLE’s campaigns are highly persistent; standard patching or
rebooting alone will not evict the threat actor once access is established. Identified
intrusions targeted telecommunications, aerospace, and other organizations in North
America and Europe. The stealthy tradecraft, long-term access, and theft of data
including intellectual property from select targets suggest that the threat group’s
primary motivation is intelligence gathering, rather than financially motivated cyber
crime. Rather than relying on off-the-shelf post-exploitation frameworks or disk-
resident backdoors, PLUME CASTLE engineered a custom, cross-platform malware ecosystem
designed to operate at the FreeBSD bootloader level on Citrix NetScaler perimeter
appliances, which means it will evade conventional endpoint detection and response (EDR)
controls while surviving system reboots, configuration resets, application patching, and
appliance firmware upgrades. On Windows servers, the threat actor operated primarily in
volatile process memory, which allowed them to largely evade EDR detection. Mandiant
also identified PLUME CASTLE exploiting Microsoft SharePoint authentication bypass
vulnerability CVE-2026-56164 as a zero-day in May 2026 (prior to Microsoft's July 2026
security update) to re-establish fileless access to previously compromised and recently
patched SharePoint servers. Mandiant submitted details regarding the zero-day flaw to
Microsoft, prompting the issuance of an official security bulletin . This blog post
demonstrates the technical sophistication and espionage tradecraft of PLUME CASTLE
operations through the intrusion lifecycle across SharePoint and NetScaler environments
and examines the technical capabilities of dozens of distinct malware families. We also
provide actionable remediation and hunting guidance for defenders. PLUME CASTLE GTIG
assesses with high confidence that the activity described in this report was conducted
by PLUME CASTLE, a suspected PRC-nexus cyber espionage cluster distinguished by
disciplined operational security, extended dwell times, and custom cross-platform
tooling designed to evade EDR controls. Across observed intrusions, PLUME CASTLE paired
zero-day and n-day perimeter exploitation with the firmware-upgrade-resistant FLASHHILL
bootkit. We also observed the threat actor pause operations when potential detection was
suspected, before returning to sustain covert collection of sensitive intellectual
property and enterprise data. GTIG links these intrusions based on shared deployment of
the custom COLDSTART malware framework across Internet Information Services (IIS) and
Windows Remote Management (WinRM) hosts, consistent ASP.NET cryptographic key-harvesting
and webshell tradecraft (PEATWIRE, FLOATWIRE, and PHASEWIRE), and identical fileless
PowerShell deserialization and telemetry-evading stagers. PLUME CASTLE activity overlaps
with activity Microsoft tracks as Storm-2562. Threat Detail PLUME CASTLE demonstrated
two primary edge-to-core intrusion patterns across Mandiant incident response
engagements: direct exploitation of external Microsoft SharePoint servers and compromise
of perimeter NetScaler gateways chained into backend Citrix StoreFront IIS servers to
pivot into internal Windows domains. Both pathways converged on ASP.NET cryptographic
key theft, fileless WinRM lateral movement using .NET deserializat

### 59. QVAC TranscribePsy2: More Accurate Multilingual Speech Recognition, from Phone to GPU

- **Publisher:** Hugging Face (`huggingface-blog`)
- **URL:** https://huggingface.co/blog/qvac/transcribepsy2
- **Published:** 2026-12-10

(no summary in feed)

### 60. Decision models in ADK

- **Publisher:** Google Cloud (`google-cloud-blog`)
- **URL:** https://cloud.google.com/blog/topics/developers-practitioners/decision-models-in-adk/
- **Published:** 2026-12-10

The new classifier API in Agent Development Kit (ADK) offers specialized decision models
to help you make fast, low-cost agent decisions without full LLM calls . In this post,
we'll show you the model-agnostic API, two real-world code samples, and our benchmark
results so that you can try a decision model in your own workflow. Agents make many
small decisions, like which sub-agent should take a ticket, whether a tool call is safe
to run, and whether a request needs a bigger model. Most agents handle these decisions
by prompting an LLM and parsing the reply. This approach works, but every decision costs
a full model call, and you get back a string that you then have to validate. A new class
of model is built for exactly these decisions: instead of generating text, a decision
model scores a fixed set of answers in a single forward pass and returns a calibrated
probability for each one. Google launched the Gemini Decisions API with Gemini Decision
1 , and several other decision models are available, such as OpenAI's Decisions API and
TypeSafe AI's Jev . They typically answer in a couple hundred milliseconds, a fraction
of the time and cost of an LLM turn. We've added the classifier API to ADK so your agent
can use any of them. The classifier takes an input and a set of typed questions, and it
returns a probability for every possible answer. The API is model-agnostic: the same
code runs on Gemini Decision 1, GPT-6 Luna, Jev, or on an LLM like Gemini 4 Hydrogen
while you prototype. Read on to learn more about the API, where we found it to be
useful, and how decision models compare with LLM-based classification in our tests.
Three question types Every classifier answers the same three kinds of question: Question
Asks Answer Choice Which label should be applied? The chosen label, plus a probability
for each label. Binary Is this statement true? The probability that it's true. Score
Where does this input fall on a rubric? The expected level, plus a probability for each
level. You can ask several questions about the same input in one call: code_block
&lt;ListValue: [StructValue([(&#x27;code&#x27;, &#x27;from google.adk.labs.classifiers
import Binary, Choice, GeminiDecisionsClassifier\r\n\r\nclassifier =
GeminiDecisionsClassifier()\r\n\r\nresponse = await classifier.classify(\r\n
input=&quot;Our API has returned 500s for 20 minutes and orders are failing.&quot;,\r\n
questions={\r\n &quot;team&quot;: Choice(\r\n instructions=&quot;Which team should
handle this ticket?&quot;,\r\n criteria={\r\n &quot;billing&quot;: &quot;Invoices,
refunds, or subscription charges&quot;,\r\n &quot;technical&quot;: &quot;Bugs, errors,
outages, or API problems&quot;,\r\n &quot;general&quot;: &quot;Product questions and
anything else&quot;,\r\n },\r\n ),\r\n &quot;urgent&quot;: Binary(\r\n
instructions=&quot;Does this block the customer\&#x27;s production use?&quot;,\r\n
),\r\n },\r\n)\r\n\r\nresponse.answers[&quot;team&quot;].choice #
&quot;technical&quot;\r\nresponse.answers[&quot;team&quot;].probabilities #
{&quot;technical&quot;: 0.97, &quot;billing&quot;: 0.02,
...}\r\nresponse.answers[&quot;urgent&quot;].probability # 0.96&#x27;),
(&#x27;language&#x27;, &#x27;lang-py&#x27;), (&#x27;caption&#x27;,
&lt;wagtail.rich_text.RichText object at 0x7f0fb6b81990&gt;)])]&gt; You always get back
one of your own labels, along with a probability that you can check against a threshold.
You can swap the model in one line: the OpenAIDecisionsClassifier() ,
TypesafeClassifier() , or LlmClassifier(model="gemini-4-hydrogen") instances all return
the same answer types. Route a workflow with the ClassifierNode class In ADK workflows,
a node can choose which edge runs next. The ClassifierNode class makes that choice with
a classifier: it asks one Choice or Binary question about its input and routes on the
answer. Because you pass the classifier in, the same workflow runs on whichever decision
model you configure. code_block &lt;ListValue: [StructValue([(&#x27;code&#x27;, &#x27

### 61. AWS Marketplace now supports Tax collection and self-service tax management for sellers in Colombia

- **Publisher:** AWS (`aws-whats-new`)
- **URL:** https://aws.amazon.com/about-aws/whats-new/2026/11/aws-marketplace-colombia-tax-collection/
- **Published:** 2026-12-10

AWS Marketplace now collects Colombian value added tax (IVA) on professional services
purchases between buyers and sellers in Colombia. When buyers and sellers transact
through AWS Marketplace, applicable Colombia VAT is calculated at the time of purchase
and included on the commercial invoice. To apply the correct tax treatment, buyers in
Colombia upload their tax ID and Taxpayer Registry Certificate ( Registro Único
Tributario or RUT ) document in Tax Settings i n the AWS Billing and Cost Management
console . Buyers receive one commercial invoice per seller tax ID, which identifies the
seller as the supplier. Colombian sellers remain responsible for issuing local
electronic invoices under Colombian regulations. To support this, AWS shares the
transaction details needed to issue local electronic invoices, along with the related
commercial invoice. Also new, sellers can now manage tax settings, tax documents, and
invoices in AWS Partner Central . These items have moved from the AWS Marketplace
Management Portal to Settings &gt; Tax and invoices, where sellers manage their tax
summary, tax interview, tax registration, tax documents, and invoices in one place.
Colombian sellers can complete their tax registration, upload their RUT for
verification, track their registration and tax verification status, and download the
buyer information they need to issue electronic invoices from their own systems. To
learn more, see Tax services: Colombia and Step 2: Provide tax information in the AWS
Marketplace Seller Guide, and AWS Tax Help: Colombia .

### 62. Route 53 Resolver endpoints is now  available on Second Generation Outpost

- **Publisher:** AWS (`aws-whats-new`)
- **URL:** https://aws.amazon.com/about-aws/whats-new/2026/12/route-53-resolver-outpost-gen-2/
- **Published:** 2026-12-10

Amazon Route 53 Resolver endpoints are now available on multi-rack second-generation AWS
Outposts racks. Enabling managed DNS resolution between your Outpost and your on-
premises network, and it runs locally on the Outpost. You can create inbound and
outbound IPv4 Resolver endpoints on multi-rack second-generation Outposts. Inbound
endpoints let your on-premises systems resolve names hosted on your Outpost, and
outbound endpoints let your Outpost resolve on-premises names. This capability was
already available on first-generation Outposts racks. Because resolution runs on the
rack, DNS keeps working even when the Outpost loses its connection to the parent Region.
Route 53 Resolver on multi-rack second-generation Outposts is available in US East (N.
Virginia), US East (Ohio), US West (N. California), US West (Oregon). Pricing is the
same as on first-generation Outposts racks, $0.125 per ENI per hour. To get started, see
the Route 53 Resolver on Outposts documentation . For pricing details, see Amazon Route
53 pricing .

### 63. Amazon SES introduces Autonomous Replies to enable AI-powered email conversations

- **Publisher:** AWS (`aws-whats-new`)
- **URL:** https://aws.amazon.com/about-aws/whats-new/2026/12/amazon-ses-autonomous-replies/
- **Published:** 2026-12-10

Amazon Simple Email Service (Amazon SES) today announces Autonomous Replies, a new
capability that enables businesses to transform email communications into intelligent,
two-way conversations powered by their AI agents. Businesses can turn order
confirmations, appointment reminders, newsletters, and other communications into
interactive experiences where recipients can ask questions, make requests, and complete
tasks without leaving their email inbox. Autonomous Replies also supports customer-
initiated conversations through dedicated email addresses, such as support or booking
addresses. With Autonomous Replies, customers can connect AI agents running on Amazon
Bedrock AgentCore or integrate their own agents and business logic using AWS Lambda.
Amazon SES manages email receiving, message threading, conversation history, and
response delivery, enabling developers to focus on their agent's intelligence and
business logic. Customers can configure, test, and monitor their conversational email
experiences through a guided setup experience in the Amazon SES console or configure the
underlying capabilities through APIs. Autonomous Replies is available in all AWS Regions
where Amazon SES is available. The guided console experience is available to customers
on SES Essentials, Pro, and Enterprise pricing plans in Regions where Amazon Bedrock
AgentCore is available. Customers using à la carte pricing can configure the capability
through APIs. To get started, open Autonomous replies in the Amazon SES console , where
a setup wizard creates every resource in a few steps. To learn more, visit Autonomous
Replies in the Amazon SES Developer Guide , and Amazon SES pricing page.

### 64. Amazon Aurora DSQL now supports point-in-time recovery

- **Publisher:** AWS (`aws-whats-new`)
- **URL:** https://aws.amazon.com/about-aws/whats-new/2026/12/aurora-dsql-point-in-time-recovery/
- **Published:** 2026-12-10

Amazon Aurora DSQL is a serverless, distributed SQL database built for the highest
levels of availability and virtually unlimited scale. With point-in-time recovery
(PITR), you can now restore your Aurora DSQL cluster to any nanosecond within a
configurable retention window of up to 35 days. PITR provides continuous backups with
sub-second granularity. Previously, periodic snapshots meant data written between
backups could not be recovered, leaving gaps in recovery coverage. Now, customers can
recover from unwanted data changes caused by human or application errors by specifying a
date and time, and Aurora DSQL creates a new cluster with the data as it existed at that
exact moment. Customers configure a retention window of 1 to 35 days using the Aurora
DSQL console, AWS CLI, or AWS SDKs. PITR is available in all AWS Regions where Aurora
DSQL is available. PITR incurs charges for storage based on average cluster size plus
journal writes retained within the configured retention window, and charges for restore
operations. For pricing information, see Aurora DSQL pricing . To learn more, see point-
in-time recovery in the Aurora DSQL User Guide.

### 65. Reconstructing molecular structures with AI

- **Publisher:** OpenAI (`openai-blog`)
- **URL:** https://openai.com/index/reconstructing-molecular-structures-with-ai
- **Published:** 2026-12-10

OpenAI and Ligo Biosciences built CryoAnalysisBench to test AI on 100 cryo-EM tasks.
GPT-6.2 Astra matched expert results on some simpler molecular structures.

### 66. Amazon CloudFront VPC origins now support NLBs with TLS listeners

- **Publisher:** AWS (`aws-whats-new`)
- **URL:** https://aws.amazon.com/about-aws/whats-new/2026/12/amazon-cloudfront-vpc-origins-nlb-tls/
- **Published:** 2026-12-10

Amazon CloudFront now supports Network Load Balancers (NLBs) with TLS listeners as
Amazon Virtual Private Cloud (Amazon VPC) origins. You can keep TLS-terminating NLBs in
private subnets and connect them to CloudFront without exposing them to the internet.
This extends VPC origins to applications that terminate TLS at Layer 4, so your NLB
handles certificate management and decryption instead of your backend targets.
Previously, VPC origins supported only NLBs with TCP listeners. To terminate TLS at your
NLB, you had to place it in a public subnet and restrict access with security groups,
access control lists, and other controls that you had to maintain over time. Now you can
place NLBs with TLS listeners in private subnets and make CloudFront the only entry
point to your application. This reduces your attack surface and simplifies security
management. To get started, add your NLB with a TLS listener as a VPC origin, the same
way you add any NLB as a VPC origin. NLBs with TLS listeners as VPC origins are
available in all AWS Commercial Regions where VPC origins is supported. There is no
additional cost for using NLBs with TLS listeners as VPC origin. To learn more, visit
CloudFront VPC origins .

### 67. Solve NCCL Communication Issues Faster with Runtime Diagnostics

- **Publisher:** NVIDIA (`nvidia-developer-blog`)
- **URL:** https://developer.nvidia.com/blog/solve-nccl-communication-issues-faster-with-runtime-diagnostics/
- **Published:** 2026-12-10

The NVIDIA Collective Communications Library (NCCL) implements multi-GPU and multi-node
communication primitives optimized for NVIDIA GPUs and networking. When...

### 68. Phonon TTS now speaks 15 languages

- **Publisher:** Hugging Face (`huggingface-blog`)
- **URL:** https://huggingface.co/blog/phonon-15-languages
- **Published:** 2026-12-10

(no summary in feed)

### 69. Accelerating Color’s beta development with open models

- **Publisher:** Hugging Face (`huggingface-blog`)
- **URL:** https://huggingface.co/blog/color-speech
- **Published:** 2026-12-10

(no summary in feed)

### 70. Open, Standardized Reporting for the EU AI Office’s Harmful Manipulation Evaluations

- **Publisher:** Hugging Face (`huggingface-blog`)
- **URL:** https://huggingface.co/blog/evaleval-eu-ai-office
- **Published:** 2026-12-10

(no summary in feed)

### 71. Running real-time analytics directly on Postgres storage

- **Publisher:** Databricks (`databricks-blog`)
- **URL:** https://www.databricks.com/blog/running-real-time-analytics-directly-postgres-storage
- **Published:** 2026-12-09

We&nbsp;recently announced that Lakehouse//RT can now run analytical queries directly on
Lakebase Postgres storage....

### 72. AWS Quick for life sciences: Specialized AI for research teams

- **Publisher:** AWS (`aws-industries-blog`)
- **URL:** https://aws.amazon.com/blogs/industries/aws-quick-for-life-sciences-specialized-ai-for-research-teams/
- **Published:** 2026-12-09

AWS Quick for life sciences brings specialized agents, skills, and industry connectors
into one governed workspace for research teams, starting with drug research. Scientists
can ask questions across internal, licensed, and public scientific data, act on the
answers, and share what they learn, all under the controls they already trust.

### 73. Rows and columns, one lake: choosing between Lakebase Postgres and Lakehouse

- **Publisher:** Databricks (`databricks-blog`)
- **URL:** https://www.databricks.com/blog/rows-and-columns-one-lake-choosing-between-lakebase-postgres-and-lakehouse
- **Published:** 2026-12-09

Picture a typical e-commerce company. The product catalog and order system run on...

### 74. Manage Amazon Redshift multi-warehouse access with an entitlement table

- **Publisher:** AWS (`aws-big-data-blog`)
- **URL:** https://aws.amazon.com/blogs/big-data/manage-amazon-redshift-multi-warehouse-access-with-an-entitlement-table/
- **Published:** 2026-12-09

Enforce dynamic, entitlement-based data security across multiple Amazon Redshift
warehouses. Map IAM Identity Center users to their authorized data scope in an
entitlement table, apply row-level security on a materialized view, and enforce it
across consumer warehouses with Amazon Redshift federated permissions.

### 75. Build persistent agents with LangSmith Managed Agents

- **Publisher:** LangChain (`langchain-blog`)
- **URL:** https://www.langchain.com/blog/langsmith-managed-agents
- **Published:** 2026-12-09

LangSmith Managed Agents gives teams a simple path to build, deploy and improve
persistent agents on any model provider, in LangSmith Cloud, BYOC or self-hosted.

### 76. What You Can Build in 24 Hours with Small Language Models on a Lenovo ThinkStation PGX (NVIDIA GB10)

- **Publisher:** Hugging Face (`huggingface-blog`)
- **URL:** https://huggingface.co/blog/Dharma-AI/lenovo-nvidia-hackathon-thinkstation-pgx
- **Published:** 2026-12-09

(no summary in feed)

### 77. Guardrails for AI agents: AWS managed proactive controls in CloudFormation and CDK

- **Publisher:** AWS (`aws-devops-blog`)
- **URL:** https://aws.amazon.com/blogs/devops/guardrails-for-ai-agents-aws-managed-proactive-controls-in-cloudformation-and-cdk/
- **Published:** 2026-12-09

AWS CloudFormation and AWS CDK now support 88 AWS managed proactive controls for data
protection and business continuity. The controls run before any resource changes to help
developers and AI agents catch common deployment mistakes, such as deleting a DynamoDB
table that is still in use, across the console, CI/CD pipelines, and AI agents.

### 78. You can now talk with AWS Quick (Preview)

- **Publisher:** AWS (`aws-whats-new`)
- **URL:** https://aws.amazon.com/about-aws/whats-new/2026/12/aws-quick-talk-preview/
- **Published:** 2026-12-09

You can now have a spoken conversation with AWS Quick about your calendar, email, and
messages on desktop and mobile, in preview.&nbsp;This update is built for moments when
you need answers and typing isn’t practical, like when you’re between meetings or away
from your desk. For example, you can catch up on unread email and ask Quick to draft
replies while walking to your next meeting. For multi-step requests, such as research,
voice mode hands the work to Quick and tells you when results are ready. When an action
needs your approval, such as sending an email, you approve it on screen. You can talk
with Quick in the US East (N. Virginia) and US West (Oregon) Regions. To learn more, see
Using voice mode in the AWS Quick User Guide . To get started with Quick, visit AWS
Quick .

### 79. Amazon Redshift simplifies federated permissions setup across multiple warehouses

- **Publisher:** AWS (`aws-whats-new`)
- **URL:** https://aws.amazon.com/about-aws/whats-new/2026/12/redshift-federated-permissions-multi-warehouse
- **Published:** 2026-12-09

Amazon Redshift now simplifies federated permissions setup and supports trusted identity
propagation (TIP) across warehouses. With this simplified setup, you register a
warehouse to use federated permissions and define data permissions once, and Amazon
Redshift automatically enforces them for TIP identities across all warehouses in your
account. Federated permissions also now support the new Amazon Redshift Serverless
express configuration experience, which lets you start running SQL on your data within
seconds. To get started, register your Amazon Redshift Serverless namespaces or
provisioned clusters with Amazon Redshift multi-warehouse using the Amazon Redshift
console or AWS CLI. You can then query all registered namespaces and clusters from any
Amazon Redshift warehouse in your account using the Redshift query editor or any
supported SQL client. Amazon Redshift federated permissions is available at no
additional cost in supported AWS Regions . To learn more, visit the Amazon Redshift
documentation.

### 80. OpenAI and Moonshot partner to introduce earlier interventions to help prevent violence-related harm

- **Publisher:** OpenAI (`openai-blog`)
- **URL:** https://openai.com/index/violence-interventions-in-chatgpt
- **Published:** 2026-12-09

Learn how OpenAI and Moonshot are strengthening ChatGPT safeguards with in-chat warnings
and temporary account pauses to help prevent violence-related harm.

### 81. Enable safe agentic payments through your agent with AgentCore payments

- **Publisher:** AWS (`aws-ml-blog`)
- **URL:** https://aws.amazon.com/blogs/machine-learning/enable-safe-agentic-payments-through-your-agent-with-agentcore-payments/
- **Published:** 2026-12-09

Amazon Bedrock AgentCore payments brings agentic checkout to your shopping agent. Add
payments across Stripe, PayPal, and Amazon Pay through one API, with hosted buyer
approval, signed mandates, and built-in observability, so your agent can complete a
purchase in the same conversation.

### 82. AgentCore payments now supports agentic commerce, with Stripe, PayPal and Amazon Pay

- **Publisher:** AWS (`aws-ml-blog`)
- **URL:** https://aws.amazon.com/blogs/machine-learning/agentcore-payments-now-supports-agentic-commerce-with-stripe-paypal-and-amazon-pay/
- **Published:** 2026-12-09

AgentCore payments, a capability of Amazon Bedrock AgentCore, now supports agentic
commerce. Merchants can build shopping agents that complete a sale inside a chat window,
with Stripe, PayPal, and Amazon Pay at launch, while the buyer approves every charge.

### 83. Building Observability and operations for humans and agents alike

- **Publisher:** AWS (`aws-management-blog`)
- **URL:** https://aws.amazon.com/blogs/mt/building-observability-and-operations-for-humans-and-agents-alike/
- **Published:** 2026-12-09

What we monitor, and how, has changed&nbsp; For years, we built operations around two
assumptions: software follows instructions, and people figure out what went wrong. Both
assumptions are being challenged as systems get more complex and AI becomes part of
them. Customer systems now span AWS, on-premises, and other clouds. AI agents run in
production, […]

### 84. Agents That Wake Up: How CUGA Listens, Acts and Reports Back

- **Publisher:** Hugging Face (`huggingface-blog`)
- **URL:** https://huggingface.co/blog/ibm-research/cuga-agents-that-wake-up
- **Published:** 2026-12-09

(no summary in feed)

### 85. AWS Transform now validates modernized .NET applications (Preview)

- **Publisher:** AWS (`aws-whats-new`)
- **URL:** https://aws.amazon.com/about-aws/whats-new/2026/12/atx-dotnet-validation
- **Published:** 2026-12-09

Today, AWS announced the preview of validation capabilities for .NET modernization in
AWS Transform . AWS Transform now checks that a transformed application behaves like the
original by running three types of validation: code completeness validation, UI
validation, and functional validation. When AWS Transform finds a difference, it updates
the code to resolve it. The transformation report includes each validation result, so
you can review evidence of how the transformation was verified. Code completeness
validation confirms that all of the original code has an equivalent in the transformed
code, with no missing code or stubs. To run UI and functional validation, select the Run
and validate applications option when you start a job in Visual Studio or in the AWS
Transform web experience. For jobs started in the web experience, validation runs in
Visual Studio. After AWS Transform verifies the build locally, it launches the original
and transformed applications and compares them. For web front ends, UI validation opens
each page, captures before-and-after screenshots, and resolves differences in appearance
or layout. For Web API back ends, functional validation calls each endpoint, compares
the before-and-after responses, and resolves differences. The transformation report
shows the screenshots and responses side by side. These capabilities are available at no
additional cost in the following AWS Regions: US East (N. Virginia), Canada (Central),
Asia Pacific (Mumbai), Asia Pacific (Seoul), Asia Pacific (Sydney), Asia Pacific
(Tokyo), Europe (Frankfurt), and Europe (London). To learn more, refer to Testing and
validation in the AWS Transform User Guide.

### 86. Deep dive Into Bigtable traffic: Troubleshoot latency and optimize queries

- **Publisher:** Google Cloud (`google-cloud-blog`)
- **URL:** https://cloud.google.com/blog/products/databases/understanding-your-bigtable-traffic-with-bigtable-access-patterns/
- **Published:** 2026-12-09

Applications built on Bigtable rarely maintain the same traffic profile that they
launched with. A table built during an initial proof of concept for single-row lookups
gradually takes on new work: A checkout service adds bounded prefix scans, a
recommendation job fetches key batches every hour, and an analytics pipeline filters
wide rows across historical versions. On the wire, all of those reads arrive through the
Bigtable data API ReadRows gRPC, and writes arrive through MutateRow or MutateRows .
Until now, operational metrics aggregated those requests by method. When a 99th
percentile ReadRows latency alert fired at 2:00 AM, on-call engineers could check
cluster CPU in System insights and inspect row-key heatmaps in Key Visualizer , yet one
question still required client-side logging or distributed tracing: Had core single-row
lookups slowed down, or did a new scan pattern skew the aggregate latency distribution?
Today, Bigtable access patterns is generally available across Enterprise and Enterprise
Plus editions at no extra cost and with no opt-in required. Bigtable automatically
classifies incoming Data API traffic into 10 query types across read, write, and read-
write operations. You can explore these breakdowns on the Access patterns page in the
Google Cloud console or query the metrics in Cloud Monitoring to troubleshoot tail
latency, isolate multi-tenant workloads, qualify tables for the in-memory tier and Data
Boost, and measure read efficiency. While these performance insights are currently
optimized for Bigtable's NoSQL APIs, we haven’t forgotten about SQL developers: SQL
query plans for Bigtable SQL give you the power to visualize execution paths, inspect
operator details, and optimize your queries directly inside the console. Let’s take a
deeper look at Bigtable access patterns — how they work, and how to use them in your own
environment. How Bigtable classifies Data API traffic The intent of a request alone
doesn't tell the full performance story of a Bigtable operation. A ReadRows call over a
row range might return three rows in a few milliseconds, or it might scan hundreds of
thousands of expired cell versions and discard nearly all of them through a filter. To
capture actual server-side work, Bigtable classifies each Data API request ( ReadRows ,
MutateRow , MutateRows , CheckAndMutateRow , and ReadModifyWriteRow ) after execution
completes using two sets of signals: Request parameters , such as whether the call
targets a single row key, multiple row keys, or a row range, whether reversed is set to
true , and which filters it applies. Execution statistics , including the rows and cells
Bigtable reads, the rows and cells returned or modified, and the response byte payload.
Filters affect classification too. Bigtable treats a read as using a simple filter when
the request applies a filter that limits column families, columns, cell counts, or
timestamps, on their own or in a short chain. Any other filter, such as a value, row
key, or row sample filter, a filter that strips values or adds labels, an interleave or
condition filter, or a long filter chain, makes it a complex filter . To see exactly
which filters count as simple, see Simple filters versus complex filters . Because a
ReadRows call can match multiple traits, Bigtable evaluates read requests in precedence
order and assigns the first matching query_type label. Let’s take a quick look at the
different query types that comprise your workload access pattern: Point read (
QUERY_TYPE_POINT_READ ) : Forward reads of a single row key that stay within small cell
and byte limits and use no filter or a simple filter. Short scan ( QUERY_TYPE_SHORT_SCAN
) | Reverse short scan ( QUERY_TYPE_REVERSE_SHORT_SCAN ) : Bounded forward or reverse
range scans of a single row range using no filter or a simple filter. Reverse scan (
QUERY_TYPE_REVERSE_SCAN ) : All other reverse reads, such as larger reverse scans,
reverse reads of row keys or multiple ranges, and reverse read

### 87. Accurate, trustworthy agents via OKF concepts and Apache Ossie models

- **Publisher:** Google Cloud (`google-cloud-blog`)
- **URL:** https://cloud.google.com/blog/products/data-analytics/using-okf-with-apache-ossie-to-model-business-metrics/
- **Published:** 2026-12-09

If you’ve started to use agents to report on business metrics, you know that agents
often struggle with metrics that aren’t numerically defined, but simply described with
text; when agents have a lot of room for interpretation, things can go sideways, fast.
Alongside Open Knowledge Format v0.3 , we recently launched OKF use cases : community
guides for using the Open Knowledge Format (OKF) with other industry standards. Each
guide covers what belongs in OKF versus other standards, how to link them, and how
agents should use them together, with a complete example you can copy. To kick things
off, today we're publishing the first OKF use case: OKF + semantic models, using Apache
Ossie (formerly OSI). Why semantic models and OKF need each other Semantic models
precisely define datasets, relationships, fields, and metric expressions so a number is
computed the same way every time. OKF captures the context around those definitions —
why a metric is defined a certain way, which breakdowns produce misleading numbers,
which fields are restricted by privacy policy, and who approved them — giving agents
both the exact calculation from the semantic model and the context plus guardrails for
when and how to use it from OKF. To show how this works in practice, our guide pairs OKF
with Apache Ossie, an open, vendor-neutral semantic model interchange format. The
practices outlined in this guide can be applied to any other semantic model framework.
This matters when helping agents work with business knowledge, which falls into three
levels of rigor: Is a number involved? Is it defined precisely enough to compute?
Example Business context No n/a Why the sales regions were reorganized Described metric
Yes No "Health score blends usage, tickets, and exec engagement" Modeled metric Yes Yes
Net revenue retention, defined in a semantic model Of the three, agents struggle most
with described metrics. Because the description sounds computable, an agent will invent
whatever joins and thresholds the prose leaves out. The result may look right, but it
can't be checked, and often disagrees with finance’s definition of the metric. Pairing
OKF with Ossie turns described metrics into modeled ones in two stages. Stage one: link
a concept to a model at a reviewed version In OKF, each unit of business knowledge is a
Markdown file called a concept, with a YAML header at the top. Two header fields (
semantic_model and semantic_model_version ) specify the path to the Ossie model file and
record the SHA-256 hash of the exact model version that was reviewed: code_block
&lt;ListValue: [StructValue([(&#x27;code&#x27;, &#x27;type: Semantic Model\r\ntitle:
Revenue model\r\nsemantic_model:
/domains/revenue/models/revenue.ossie.yaml\r\nsemantic_model_version:
sha256:9f3c1a…&#x27;), (&#x27;language&#x27;, &#x27;&#x27;), (&#x27;caption&#x27;,
&lt;wagtail.rich_text.RichText object at 0x7f0fb6725290&gt;)])]&gt; The concept's text
can then reference specific entities in the model using a #kind:name fragment:
code_block &lt;ListValue: [StructValue([(&#x27;code&#x27;, &#x27;Prefer [`net_revenue_re
tention`](/domains/revenue/models/revenue.ossie.yaml#metric:net_revenue_retention)\r\nov
er raw expansion arithmetic; it already nets downgrades.\r\n\r\n[`employee.full_name`](/
domains/revenue/models/revenue.ossie.yaml#field:employee.full_name)\r\nexists in the
model and is closed to reporting under privacy policy PRV-4.&#x27;),
(&#x27;language&#x27;, &#x27;&#x27;), (&#x27;caption&#x27;,
&lt;wagtail.rich_text.RichText object at 0x7f0fb5fe45d0&gt;)])]&gt; A single concept can
cover an entire model without needing a separate file for every metric. Instead of
writing SQL, the agent requests a metric and the fields to group or filter by, using the
names defined in the model. If the hash no longer matches, consumers know the model
changed after the concept was approved. Stage two: declare the approved query surface
for a metric For critical metrics, a concept can define an approved query surf

### 88. Synchronizing Data between Delta Lake and Borderless Lakehouse using Cloud Dataflow

- **Publisher:** Google Cloud (`google-cloud-blog`)
- **URL:** https://cloud.google.com/blog/products/data-analytics/continuous-change-data-synchronization-for-delta-lake/
- **Published:** 2026-12-09

As modern data architectures evolve, organizations often need to migrate or continuously
synchronize data between Lakehouse type storage solutions. One common scenario is
syncing data between a Delta Lake lakehouse and Google's Apache Iceberg-powered
borderless Lakehouse . Existing solutions do not provide a scalable and efficient
mechanism to perform this synchronization. Google Cloud Dataflow , built on Apache Beam
, provides a robust framework for large scale data processing through key features such
as autoscaling and dynamic work rebalancing. These features allow Dataflow to perform
both initial bulk data migrations from Delta Lake to borderless Lakehouse as well as
subsequent continuous Change Data Capture (CDC) synchronizations in a scalable and
efficient manner. Recent advancements in Dataflow connectors Apache Iceberg and Delta
Lake are open table formats that can be used to manage large scale data lakes. Both
these formats add metadata on top of object storage systems such as Google Cloud Storage
to provide features such as ACID transactions, schema evolution and time travel. Both
products have a large open source ecosystem and are widely used in the industry. Apache
Iceberg is designed to be vendor neutral and uses a tree based manifest structure to
track data files. Delta Lake is primarily used by the Spark and Databricks ecosystem and
uses write ahead transaction log files to track data. Apache Beam and Google Cloud
Dataflow have introduced dedicated I/O connectors for Delta Lake and Iceberg, greatly
simplifying pipeline construction: Delta Lake Connector: Allows high-throughput reading
of full Delta Lake tables as well as querying Delta Lake's Change Data Feed (CDF). See
the Apache Beam Delta Lake Connector for source code and technical details. Lakehouse /
Iceberg Connector: Enables direct ingestion of Beam records into Apache Iceberg tables.
This connector can be used to write data to any Iceberg table through Iceberg REST
catalog, including Iceberg tables available in borderless Lakehouse. See the Apache Beam
Iceberg Connector for details. Both these connectors are implemented using Dataflow’s
managed I/O architecture allowing Dataflow services to automatically bring in the latest
updates and improvements to the connectors. Delta Lake to borderless Lakehouse data
synchronization is done in two phases. An initial data synchronization to bring in data
from Delta Lake to the borderless Lakehouse at a given version. A scheduled
synchronization to bring in the change data after the initial synchronization. (Before
performing this Delta Lake Change Data Feed has to be enabled.) Initial Data
Synchronization Before starting continuous change synchronization, an initial bulk copy
of existing table snapshots must be executed. Existing solutions like the Dataflow job
builder for Delta Lake tables or custom Beam SQL, Java, or Python pipeline can be used
to establish baseline table parity. For quick initial migration via Beam SQL shell :
code_block &lt;ListValue: [StructValue([(&#x27;code&#x27;, &#x27;-- Definte the source
Delta Lake table.\r\nCREATE EXTERNAL TABLE my_delta_table (\r\n my_field_1,\r\n
my_field_2,\r\n ...,\r\n)\r\nTYPE delta ...;\r\n\r\n-- Define the destination Borderless
Lakehouse table.\r\nCREATE CATALOG my_catalog\r\nTYPE iceberg\r\nPROPERTIES
(...);\r\n\r\nCREATE EXTERNAL TABLE my_catalog.my_namespace.my_table (...) TYPE iceberg
...;\r\n\r\n-- Perform initial synchronization.\r\nINSERT INTO
my_catalog.my_namespace.my_table\r\nSELECT my_field_1, my_field_2, ... \r\nFROM
my_delta_table;&#x27;), (&#x27;language&#x27;, &#x27;&#x27;), (&#x27;caption&#x27;,
&lt;wagtail.rich_text.RichText object at 0x7f0fb6c88f90&gt;)])]&gt; For an end-to-end
SQL script, please see the Apache Beam example . Change Data Capture (CDC) for
Subsequent Synchronization To propagate ongoing modifications without re-copying whole
tables, you must enable Delta Lake's Change Data Feed (CDF): Set the table property
delta.enableChangeDat

### 89. How Mazda and OpenAI are rethinking automotive design with Astra

- **Publisher:** OpenAI (`openai-blog`)
- **URL:** https://openai.com/index/mazda-openai-automotive-design-astra
- **Published:** 2026-12-09

Mazda and OpenAI explore AI agents for automotive design, using simulations to test
crash components, improve aerodynamics, and inform future research.

### 90. One year of Gemini on GenAI.mil

- **Publisher:** Google Cloud (`google-cloud-blog`)
- **URL:** https://cloud.google.com/blog/topics/public-sector/one-year-of-gemini-on-genaimil/
- **Published:** 2026-12-09

One year ago, the Department of War’s (DoW) Super Intelligence Office (SIO; formerly the
Chief Digital and Artificial Intelligence Office) selected Google Cloud for its
inaugural enterprise agentic capability on GenAI.mil. Available to roughly 3 million
civilian and military personnel for unclassified work, the platform launched with a
clear vision: eliminate friction and administrative toil, accelerate workflows, and
place advanced agentic technology directly into the hands of the entire department.
Today, GenAI.mil has more than 1.7 million active users, who have collectively built
over 600,000 Gemini agents and made nearly 300 million queries. Since launch, we have
continued to add roughly one new feature per month, enabling users to generate slide
decks and documents, create images and Skills (automated, reusable agentic workflows),
and collaborate with team members through Projects and Gemini Notebook. Commercial
velocity at mission speed A common misconception is that government modernization
typically lags behind private sector innovation. With the forward-leaning leadership of
the DoW and the SIO, that gap is closing. Through close collaboration with Google Cloud,
the DoW brought this platform to life in just 54 days from decision to deployment,
setting a new benchmark for rapid implementation. Operating in Google Cloud’s secure,
FedRAMP High and IL5-authorized environment, defense personnel now access most
commercial-grade agentic capabilities and models on the same day as commercial release.
In the past year, GenAI.mil users gained access to continuous model upgrades and
advanced capabilities directly within their environment. From chat to action: Reducing
administrative toil across the Department In March 2026, the rollout of Agent Designer
transformed how personnel interact with agentic capabilities. Rather than relying on
one-size-fits-all tools, users are building tailored, no-code agents using natural
language prompts to automate repetitive, time-consuming administrative and analytical
workflows, all while keeping humans firmly in the loop as the final decision makers. By
reclaiming time previously spent on manual processes, personnel can focus their energy
where it matters: delivering on mission priorities. Across every level of the
department, service members and civilians are actively tackling everyday office
work—from streamlining procurement paperwork to expediting compliance reviews and
document formatting: Army XVIII Airborne Corps: A team of technical writers used Gemini
agents to synthesize, update, and format a 2,000-plus page administrative planning
package—spanning more than 200 Word, PowerPoint, Excel, and PDF documents—compressing a
documentation effort that traditionally takes 9 to 12 months to six weeks. Air Force
Wing Inspection Team: Airmen processed unstructured inspection notes in real time into
standardized reports, allowing the Inspector General team to identify, resolve, and
retest a critical flight issue immediately instead of waiting 3 to 6 months for the next
review cycle. Defense Logistics Agency (DLA): Procurement staff streamlined routine
procurement and contracting paperwork by reducing Statement of Work (SOW) drafting from
weeks to hours—helping staff meet deadlines to capture $1 million in time-sensitive
funding. Naval Base Port Operations: Personnel automated routine shipyard maintenance
administration—including vessel repair SOWs, vendor market-survey notices, and standard
engineering weight-displacement calculations—cutting technical paperwork preparation
from 3 to 4 hours to less than 15 minutes. Walter Reed Army Institute of Research:
Policy analysts built a proposal-audit agent in 1.5 days to check formatting, budget
consistency, and policy compliance—freeing up a full-time staff member previously
dedicated to manual review—alongside agents that digest research literature and automate
routine regulatory reporting. With the release of Gemini Notebook on GenAI.mil last
month,

### 91. How we cut our coding agent costs by 50% in production with Unity Gateway Smart Router

- **Publisher:** Databricks (`databricks-blog`)
- **URL:** https://www.databricks.com/blog/how-we-cut-our-coding-agent-costs-50-production-unity-gateway-smart-router
- **Published:** 2026-12-09

Unity Gateway Smart Router sets a new Pareto frontier for coding agent quality and
cost...

### 92. Scaling the Gemini agent for every business

- **Publisher:** Google Cloud (`google-cloud-blog`)
- **URL:** https://cloud.google.com/blog/products/ai-machine-learning/whats-new-gemini-agent/
- **Published:** 2026-12-09

Two months ago at Gemini at Work , we introduced the Gemini agent as a single, universal
agent for work. You give it objectives, not step-by-step instructions. From one prompt
window, it draws on your business context, memory, and reusable skills to complete
multi-step work across research, analysis, code, and media. Starting today, we are
rolling out global access to the Gemini agent for organizations of every size, from
small businesses to global enterprises, along with expanded capabilities. It's optimized
for Gemini 4 Neon and available directly in Google Workspace, with specialized coworker
agents called minis, expanded model choice, built-in governance, and simple self-serve
onboarding. Sundar shares more about our company-wide approach in his blog . Since
October, early-access customers of all sizes have moved the Gemini agent into daily
production, from global enterprises like AirAsia Next, Deloitte and Pyl.Tech , to lean
teams like comethru and creative agencies like Inveniv . Their feedback has been clear -
the Gemini agent is transforming how they do their work. One universal agent, invoked
from everywhere you work An agent for work cannot live inside a closed silo, and you
should not have to switch tools or copy drafts across apps to get work done. We designed
the Gemini agent to be interacted with directly from whichever surface you are already
in, backed by connectivity to your systems and one continuous cloud memory and set of
skills. Invoke the same agent across every surface : With the Gemini agent, your
context, memory, and skills stay synchronized on every surface. Start an objective on
the web, follow up on mobile (iOS and Android), trigger developer and operational
workflows from the CLI, and pick up the same task directly inside Google Workspace,
Slack, and your other daily tools. Persistent cloud execution : The Gemini agent runs
continuously in the cloud rather than inside a single browser tab. You can assign a
multi-step objective or schedule a recurring job, close your laptop, and return to
finished work from any device or channel. Open interoperability across your stack: You
do not have to standardize on one productivity suite. Through native integrations and
open Model Context Protocol (MCP) standards, teams can use Gemini to orchestrate
governed, multi-step work across BigQuery, Google Workspace, Jira, Microsoft 365,
Sharepoint, Teams, Salesforce, ServiceNow, Slack, and more. Reusable organizational
skills: Your teams can turn any proven multi-step process into a shared skill using
natural language. Once published to a governed catalog, colleagues across your
organization can run that skill safely under their own existing permissions. Scaling
execution with specialized agents, called minis Accelerating individual tasks is only
the first step. In most enterprises, execution stalls in the handoffs between people and
systems, from customer onboarding and vendor intake to weekly pipeline reconciliation
and launch readiness. Alongside your Gemini agent, you can now build specialized agents,
called minis. You direct them in plain language: assign standing responsibilities, give
feedback, and teach them reusable skills as workflows evolve. Because individual and
team work have different identity and access requirements, minis come in two forms:
Personal minis for individual scale: Personal minis operate as dedicated extensions of
your own Gemini agent. They run on your behalf, access only the systems and data you
grant them, and interact exclusively with you. Now you can split complex projects into
parallel work streams and delegate standing tasks across your connected tools. Team
minis for shared work: Team minis are built to collaborate with groups and run
continuously across shared workflows. They can surface blockers early, prepare next
steps, and learn from team feedback and shared skills. Because a team mini serves a
group and acts as a coworker, it receives its own verified corporate identity with

### 93. The latest governance, cost efficiency, and platform updates in Gemini

- **Publisher:** Google Cloud (`google-cloud-blog`)
- **URL:** https://cloud.google.com/blog/products/ai-machine-learning/sharing-the-latest-updates-in-gemini-this-month/
- **Published:** 2026-12-09

Every enterprise adopts AI differently based on its organizational structure, specific
use cases, and risk tolerance. For some, that looks like putting AI in the hands of
every employee on day one and tailoring workflows as teams scale. For others, it means
automating backend processes, embedding agents directly into customer-facing apps, or
accelerating software development. That is why we built Gemini to meet you where you
are. The universal Gemini agent works across your daily tools and enterprise data.
Powering that experience is an open agentic platform where your technical teams build
and run custom agents -- with the freedom to pick the best models and frameworks for the
job. Regardless of where you start, every agent runs on the same underlying
architecture, giving you consistent governance guardrails and centralized admin
oversight across your entire business. As agents gain deeper access to enterprise data,
tools, and high-volume workloads, two priorities stand out for every platform and
security team: governing agent behavior with confidence and scaling AI workloads with
predictable economics. This month, we’re introducing a wave of platform capabilities to
help enterprise developers: Strengthen governance and security across every agent:
Enforce intent-based guardrails, verify content provenance, and continuously monitor
agent behavior with zero added latency - so teams can catch anomalies and meet
regulatory requirements without slowing down live workflows. Optimize cost efficiency
and control AI spend: Cut costs on background tasks by up to 50%, lower latency and
spend on routing decisions, and maintain clear visibility and control over token
consumption as your agent fleets scale. Alongside these updates, we’re also expanding
our sandbox and evaluation capabilities to help you build, run and optimize agents
reliably at scale. Read on to see what’s new. Govern and secure agent behavior with
confidence Effective agent governance has to understand context, verify content
provenance, and monitor agent behavior continuously without slowing down live workflows.
At Google Cloud, governance is built into every layer of the stack — unifying verifiable
identity, runtime guardrails, and centralized policy enforcement across first-party,
custom, and third-party agents alike. Building on our broader suite of enterprise
security and governance controls we announced in July , we’re rolling out the following
capabilities to general availability this week: Semantic Governance Policy : Move past
static keyword filters by defining guardrails based on context and natural intent. This
ensures consistent policy and safety enforcement even when agents encounter ambiguous or
adversarial prompts. Verify AI API : Meet growing provenance and regulatory requirements
by detecting Google-generated and other AI-generated images and reading C2PA credentials
in a single call. The API returns a five-level confidence score so teams can automate
content labeling and route borderline cases to review. Skills in Agent Registry :
Centralize discovery, versioning, and access control for agent tools and skills in a
single catalog, allowing teams to share vetted capabilities across their organization
instead of rebuilding integrations from scratch. Agent Anomaly Detection : Continuously
monitor live agent behavior to spot abnormal, unexpected, or malicious activity.
Security and platform teams get automatic alerts and safeguards against infinite
execution loops, behavioral drift, and prompt injection attempts. How customers are
governing their agents with Gemini "Manually coding guardrails into every individual
agent creates a significant bottleneck at enterprise scale. By using Semantic Governance
Policy, Carrier has established a single, declarative control point that evaluates
proposed tool calls against real-time user intent. Moving to plain-language, gateway-
level security policies has simplified compliance management and strengthened prompt-
injecti

### 94. Bringing context to Gemini agent: Introducing 20+ partner plugins and 300+ connectors

- **Publisher:** Google Cloud (`google-cloud-blog`)
- **URL:** https://cloud.google.com/blog/topics/partners/introducing-partner-plugins/
- **Published:** 2026-12-09

Generative AI has already changed how work gets done. But today, this work happens
across many disconnected systems — from issues in Jira and files in Box to telemetry in
Datadog, customer records in Salesforce, and relational databases in Oracle AI Database.
For the first time, Google Cloud is launching partner plugins for the Gemini agent ,
starting with an initial cohort of 20+ validated hero plugins alongside day-one support
for 300+ Model Context Protocol (MCP) connectors across Team and Enterprise plans. You
can explore our complete partner ecosystem in AI Solution Finder . Customers in our
Early Access Program (EAP) are already seeing results in production. Companies including
AirAsia Next, BBVA, Capgemini, Deloitte, and Pyl.Tech are using the Gemini agent to
orchestrate multi-step workflows across their existing tools, deliver review-ready work
with human oversight, and free teams to focus on higher-value business outcomes . Read
on for a deeper dive into these partner plugins and how you can use them for your work.
What are partner plugins? A common question we hear is how a partner plugin differs from
a standard connector. While a standalone connector simply links the Gemini agent to an
app so it can read data and take actions, a partner plugin pairs that Model Context
Protocol (MCP) connection with expert-written skills built directly by the software
provider. Instead of forcing you to write complex prompts, plugins teach the Gemini
agent the best practices and multi-step workflows to get work done right out of the box.
Operating across third-party software requires enterprise-grade boundaries, identity
verification, and auditability. Partner plugins operate under built-in governance from
day one: Zero data movement for training: Gemini queries data directly in place within
partner systems using authenticated APIs. Customer data is never used to train or fine-
tune Google foundation models. Strict user permission inheritance: Partner plugins
strictly inherit each user’s existing OAuth 2.0 credentials and role-based access
control (RBAC). If an employee lacks access to an Airtable base, a Jira project, or a
Salesforce record, Gemini cannot view or alter it on their behalf. Agent anomaly
detection and semantic policy: Real-time telemetry monitoring catches infinite execution
loops, behavioral drift, and prompt injection attempts before they reach users. Semantic
Governance Policy evaluates actions against corporate guidelines using natural intent
rather than brittle keyword blocklists. Admin control over human-in-the-loop safeguards:
Admins have the option to configure approval gates for specific actions like updating
tickets, modifying records, changing pricing, or publishing communications. When
enabled, the Gemini agent pauses and previews the proposed change for human confirmation
before executing. Agentic Data Cloud: Knowledge Catalog is enabled by default in Gemini
agent, grounding answers in trusted enterprise business data to deliver nearly 4x higher
accuracy, up to 33% lower latency, and up to 75% fewer tokens. Validated plugins and
connectors for Gemini agent available today Plugins and connectors for the Gemini agent
available today Alongside Geminiforce — our strategic partnership expansion with
Salesforce, bringing live Salesforce data, workflows and prebuilt sales skills into
Gemini agent, alongside expanded Slack integrations and Tableau capabilities —
organizations with Gemini can activate validated partner plugins across five domains: 1.
Productivity and collaboration Transforming everyday teamwork, project orchestration,
and unstructured content into active execution: Airtable : Connects the Gemini agent to
your Airtable workspace so teams can explore bases, update records, and run repeatable,
multi-step workflows across projects, campaigns, and operations using existing
permissions. Box : Enables the Gemini agent to search and retrieve files, read and
analyze documents, extract structured metadata, w

### 95. The Citizen Evaluator: the missing half of the Citizen Developer

- **Publisher:** LangChain (`langchain-blog`)
- **URL:** https://www.langchain.com/blog/citizen-evaluator-developer
- **Published:** 2026-12-09

To get agents into production successfully, SMEs also need to evaluate and improve agent
behavior over time. We call this role the Citizen Evaluator. Learn more.

### 96. Building Persistent Agents

- **Publisher:** LangChain (`langchain-blog`)
- **URL:** https://www.langchain.com/blog/building-persistent-agents
- **Published:** 2026-12-09

Persistent agents work toward goals, stay always on, improve over time, and span teams
and tools. Learn how to design, observe, and govern their behavior.

### 97. Toward goal-oriented agent improvement with LangSmith Engine

- **Publisher:** LangChain (`langchain-blog`)
- **URL:** https://www.langchain.com/blog/goal-oriented-agent-improvement-langsmith-engine
- **Published:** 2026-12-09

LangChain introduces Goals in LangSmith Engine. Users describe what they want to achieve
in natural language, and Engine uses that objective to decide where to investigate and
which improvements to pursue. Learn more.

### 98. LangSmith Tool Gateway: Secure, governed tool use for agents

- **Publisher:** LangChain (`langchain-blog`)
- **URL:** https://www.langchain.com/blog/langsmith-tool-gateway
- **Published:** 2026-12-09

LangSmith Tool Gateway, now in Public Beta, handles credentials, identity, and access
for every agent tool call, with policies, approvals, and traces.

### 99. How much water and electricity does AI use?

- **Publisher:** OpenAI (`openai-blog`)
- **URL:** https://openai.com/index/how-much-water-and-electricity-does-ai-use
- **Published:** 2026-12-09

New research estimates the energy, water and emissions used to answer ChatGPT and Codex
queries. Explore the findings, methodology and limits.

### 100. AWS Workload Credentials Provider now supports Region failover for AWS Secrets Manager

- **Publisher:** AWS (`aws-whats-new`)
- **URL:** https://aws.amazon.com/about-aws/whats-new/2026/12/aws-workload-credentials-provider-failover/
- **Published:** 2026-12-09

The AWS Workload Credentials Provider now supports Region failover, improving
availability for applications that use AWS Secrets Manager during Regional disruptions
or throttling.&nbsp;If your primary Region becomes unavailable, the provider
automatically retrieves secrets from a failover Region that you configure, so your
applications can continue to retrieve secrets during a Regional disruption. &nbsp; The
provider always tries your primary Region first and fails over only when it encounters
errors that might succeed in another Region, such as service errors, timeouts, or
throttling. For role-based access, the provider also fails over AWS STS credential
requests. To use this feature, configure a default failover Region or specify different
failover Regions for individual secrets. Your secrets need to exist in both Regions with
the same name and value. Secrets Manager multi-Region secrets handle this automatically.
&nbsp; Region failover is available in all AWS Regions where AWS Secrets Manager is
available. To get started, see the documentation and the GitHub repository.

### 101. AWS Direct Connect announces maintenance signaling BGP communities

- **Publisher:** AWS (`aws-whats-new`)
- **URL:** https://aws.amazon.com/about-aws/whats-new/2026/12/direct-connect-maintenance-bgp/
- **Published:** 2026-12-09

AWS Direct Connect now signals planned maintenance events using BGP communities, giving
customers an explicit trigger to fail over traffic before routes are withdrawn.
Previously, Direct Connect prepended the AS path before maintenance, but this wasn't
always sufficient to shift traffic — particularly when customers use AS path prepending
at varying lengths in their own networks. The existing prepend continues, and Direct
Connect now also attaches two BGP communities to routes from endpoints under
maintenance: 7224:2200 and the RFC 8326 GRACEFUL_SHUTDOWN well-known community
(65535:0). Customers can configure their routers to match these communities and reroute
traffic according to their own routing policy while routes are still being advertised on
the maintenance path. For example, an import policy can lower local preference or
prepend the customer's own ASN when 7224:2200 is present. Routers that implement RFC
8326 can also act on the GRACEFUL_SHUTDOWN community natively. Once configured, the
policy applies to all future maintenance events automatically — no per-event action
required. This feature is available on private virtual interfaces and transit virtual
interfaces across all AWS Direct Connect locations. To learn more, see the Direct
Connect maintenance documentation.

### 102. Amazon RDS for SQL Server supports BYOM major version upgrade and Developer Edition snapshot restore

- **Publisher:** AWS (`aws-whats-new`)
- **URL:** https://aws.amazon.com/about-aws/whats-new/2026/11/rds-sql-server-byom-and-developer-edition-enhancements/
- **Published:** 2026-12-09

Amazon Relational Database Service (Amazon RDS) for SQL Server now supports major
version upgrades for Bring Your Own Media (BYOM) instances. You can also now restore
snapshots from License Included instances to Developer Edition, and from Developer
Edition instances to BYOM. With BYOM, you can bring your own SQL Server licenses through
License Mobility benefits and still get the fully managed experience of Amazon RDS. You
can now upgrade your existing BYOM DB instances to a newer SQL Server major version,
such as SQL Server 2019 to SQL Server 2022, without re-creating them. You can also
restore snapshots of License Included Standard and Enterprise Edition instances to
Developer Edition, and snapshots of Developer Edition instances to BYOM Standard and
Enterprise Edition. For example, you can copy a production License Included database
into a low-cost Developer Edition instance for development and testing. Also, after you
validate your workload on Developer Edition, you can restore it to BYOM Standard or
Enterprise Edition for production, using your own SQL Server licenses. These features
are available in all AWS Regions where Amazon RDS for SQL Server BYOM and Developer
Edition are available, including the AWS GovCloud (US) Regions. To learn more, see Bring
Your Own Media for Amazon RDS for SQL Server &nbsp;and&nbsp; Working with SQL Server
Developer Edition on RDS for SQL Server. For pricing details, see Amazon RDS for SQL
Server Pricing .

### 103. Amazon EKS Cluster Insights now provides CA rotation worker node status

- **Publisher:** AWS (`aws-whats-new`)
- **URL:** https://aws.amazon.com/about-aws/whats-new/2026/12/eks-cluster-insights-ca-rotation-status/
- **Published:** 2026-12-09

Amazon Elastic Kubernetes Service (Amazon EKS) now includes a cluster insight that shows
whether your worker nodes are ready for a certificate authority (CA) rotation. Cluster
Insights automatically scans your Amazon EKS clusters for issues that can affect
operations and upgrades. The new insight helps platform teams keep worker nodes
connected during a cluster CA rotation. Worker nodes that don't trust the successor CA
lose connectivity to the cluster when it is activated. AWS automatically updates Amazon
EKS Auto Mode and AWS Fargate worker nodes so they stay connected, while you update the
nodes you manage, such as managed node groups. The insight appears automatically when a
CA rotation on your cluster requires action, and it shows the readiness status of each
worker node, along with the activation date and a recommended next step. The CA rotation
worker node status insight is available in the Amazon EKS console and API at no
additional cost, and there is nothing to enable. It is available in all AWS Regions
where Amazon EKS CA rotation is available. To learn more, see Rotate the EKS cluster
certificate authority (CA) and the cluster insights documentation .

### 104. Using AI agents with Amazon Braket

- **Publisher:** AWS (`aws-quantum-blog`)
- **URL:** https://aws.amazon.com/blogs/quantum-computing/using-ai-agents-with-amazon-braket/
- **Published:** 2026-12-09

This post was contributed by Ishaan Pakrasi, Laurence Lu, and Kshitij Chhabra (AWS).
Developers and researchers use AI agents, such as Kiro, Claude Code, Codex, and Cursor,
to write quantum programs. These agents write circuits, debug code, and set up
experiments. By default, they have general knowledge of quantum computing and AWS. To
run those […]

### 105. Building Twist, a multimodal content understanding platform

- **Publisher:** Google Cloud (`google-cloud-blog`)
- **URL:** https://cloud.google.com/blog/products/media-entertainment/building-twist-multi-modal-video-understanding-at-scale/
- **Published:** 2026-12-09

An editor needs the romantic beat from a film's climax to cut a new trailer. A
showrunner wants to recall a storyline between two characters from a few seasons ago
before weaving a new one. An engineer needs good descriptions of the latest episodes to
improve a recommendation system. Three different teams with three different
requirements, but with one shared dependency: Each of them needs a system that
understands what happens inside a piece of video content in depth. This shared
dependency is the motivation for Twist, the internal video understanding platform
developed by the Bertelsmann AI Hub together with internal business units. Twist
analyzes a piece of video once, and once only, and produces a single, richly structured
content representation. Everything downstream, such as search, chat, trailers, and
agentic workflows, uses this single representation instead of going back to the video
repeatedly. Twist supports teams across Bertelsmann as diverse as a television writers'
room, a marketing team cutting promos, and a data department building recommendations.
This post describes how we got there: why the obvious approaches do not scale, what
Twist knows about a video, how the pipeline builds that knowledge, and how we evaluate
whether any of it is actually reliable. From classical models to VLMs and back again Not
too long ago, deep narrative video understanding still looked close to impossible at
scale. What typically existed instead was an orchestrated assembly of specialized
models: face recognition for character tracking across an episode, speech-to-text for
transcripts, and shot detection for structure. These approaches have been used across
Bertelsmann for years, including for narrative understanding . But these methods have a
ceiling: context. A face recognition model can tell you that a character is on-screen,
but it doesn’t tell you that this is the scene in which the character decides to leave.
At first sight, vision language models (VLMs) lift this ceiling: Give a video clip to a
modern VLM such as Google Gemini and it will describe what is visible, identify objects,
follow dialogue, and answer questions about what is happening, all in one go and all in
context. Fig. 1: Twist architecture designed to serve numerous use cases from a single
video analysis run Steadily growing context windows suggest doing this across an entire
episode or film. So, why not rerun the analysis every time someone has a new question?
The reasons are twofold, and both get worse the more content you run through. First,
accuracy over long inputs. Even when a full episode fits inside the context window, we
found that analyzing it in small batches and building up gives more reliable results. A
single long pass makes it harder to: keep track of details in the middle of the video
weigh each scene’s importance to the story correctly detect when prior knowledge is
being applied in the wrong way The second reason is cost-efficiency. Working with text
is far more economical than high-quality multimodal inference, and is likely to stay
that way for some time. If every trailer request, every advertising tag, and every
synopsis triggers a fresh pass, cost scales with the number of questions asked rather
than with the amount of content you own. And while a content library is finite, the
questions people want to ask about it are typically not. As a consequence, the key
insight of Twist is simple: VLMs are essential to video understanding and many valuable
downstream use cases, but you should only ever have to run a piece of content through
them once. What Twist knows about a video Fig. 2: Twist captures a movie holistically,
from lines of dialogue to season-wide storylines At its core, Twist generates a dense,
timestamped, and, most importantly, connected representation at several levels at once:
At the most granular level, Twist records shot boundaries, visual descriptions, camera
information, visible characters and objects, and timestamped dialogue

### 106. AWS Cloud Financial Management: Key 2026 re:Invent Launches to Turbocharge Your FinOps Practice

- **Publisher:** AWS (`aws-cloud-financial-management-blog`)
- **URL:** https://aws.amazon.com/blogs/aws-cloud-financial-management/aws-cloud-financial-management-key-2026-reinvent-launches-to-turbocharge-your-finops-practice/
- **Published:** 2026-12-09

We set three themes for this year's re:Invent launches and sessions: 1) visibility and
control over AI costs, 2) strengthening FinOps practices with AI, and 3) foundational
FinOps excellence. With the CFM program now wrapped, I'm proud to say we delivered on
all three, and went well beyond them. There's a lot to cover. I will highlight a few
launches released from November 2026 through re:Invent 2026, and how you can bolt these
"turbochargers" onto your FinOps engine for a smoother ride into 2027.

### 107. Announcing AI cost governance in AWS Billing and Cost Management

- **Publisher:** AWS (`aws-cloud-financial-management-blog`)
- **URL:** https://aws.amazon.com/blogs/aws-cloud-financial-management/ai-cost-governance/
- **Published:** 2026-12-09

AWS announces AI cost governance in AWS Billing and Cost Management, a free capability
that shows your AI spend across Amazon Bedrock, AWS Quick, and Kiro within minutes of
usage, and lets you set AI budgets that alert you when spend reaches a threshold you
set. For Amazon Bedrock, you can also block new spend in selected linked accounts when
an account-level budget is reached.

### 108. Can Your Agent's Memory Find the Answer? Introducing recall-eval

- **Publisher:** Hugging Face (`huggingface-blog`)
- **URL:** https://huggingface.co/blog/recall-eval
- **Published:** 2026-12-09

(no summary in feed)

### 109. Spark is now the best engine for batch and real-time processing

- **Publisher:** Databricks (`databricks-blog`)
- **URL:** https://www.databricks.com/blog/spark-now-best-engine-batch-and-real-time-processing
- **Published:** 2026-12-09

If you run Apache Spark™ and need millisecond latency, the answer had previously...

### 110. Amazon RDS for Oracle now supports October 2026 Release Update and Supplemental Patch Bundle

- **Publisher:** AWS (`aws-whats-new`)
- **URL:** https://aws.amazon.com/about-aws/whats-new/2026/12/rds-oracle-oct-2026-ru-spb/
- **Published:** 2026-12-08

Amazon Relational Database Service (Amazon RDS) for Oracle now supports the Oracle
October 2026 Release Update (RU) for Oracle Database versions 19c, 21c, and 26ai, and
the corresponding Supplemental Patch Bundle (SPB) for Oracle Database versions 19c and
26ai. We recommend upgrading to the October 2026 RU as it includes 14 new security
patches for Oracle database products. The SPB includes additional database patches
recommended by Oracle for specific use cases, such as Oracle Spatial, Oracle Data Pump,
and Oracle GoldenGate. This release also includes the updated Oracle time zone file (DST
version 47), which reflects the move to permanent UTC offsets in Manitoba and the
Northwest Territories in Canada (effective November 1, 2026). If you store timestamps
that include time zone information for these areas, the updated time zone file keeps
that data aligned with the new rules. You can apply the October 2026 RU from the Amazon
RDS Management Console, or by using the AWS SDK or CLI. To automatically apply updates
to your database instance during your maintenance window, enable Automatic Minor Version
Upgrade. You can apply the SPB for new database instances, or upgrade existing instances
to it by selecting the "Supplemental Patch Bundle Engine Versions" checkbox in the AWS
Console. You can also use AWS Organizations upgrade rollout policy to stagger automatic
minor version upgrades for your Amazon RDS database instances. This feature allows you
to automatically apply updates to non-production environments, validate the updates, and
then automatically apply the same update to production environments. For details on each
engine version, see the Amazon RDS for Oracle Release Notes .

### 111. Account Resolution Center is now available in AWS Support

- **Publisher:** AWS (`aws-whats-new`)
- **URL:** https://aws.amazon.com/about-aws/whats-new/2026/12/account-resolution-center/
- **Published:** 2026-12-08

AWS announces Account Resolution Center, a guided, self-service experience in AWS
Support Center. Previously,&nbsp;customers with restricted account access completed
verification or recovery through separate tools and communications, often contacting
multiple AWS teams without a single view of required actions and status.&nbsp;Account
Resolution Center streamlines account verification and recovery in a unified experience
with guided steps and clear progress tracking at no additional cost. For account
verification, customers can provide requested identity or business information and
documents. For account recovery, customers can secure account access, review the
resources found in their account, confirm which ones they did not authorize, and submit
their recovery request. After customers complete the required actions, AWS reviews their
request and restores account access when the requirements are met. Customers can choose
Get Help for additional assistance. Account Resolution Center is available to AWS
customers in the US East (N. Virginia) and supports all 13 AWS Management Console
languages. To get started, sign in to AWS Support Center as the account root user and
open Account Resolution Center . To learn more about account verification and recovery,
see the Support User Guide .

### 112. Amazon S3 Tables now support up to 100,000 tables per table bucket

- **Publisher:** AWS (`aws-whats-new`)
- **URL:** https://aws.amazon.com/about-aws/whats-new/2026/12/s3-tables-100k-per-bucket/
- **Published:** 2026-12-08

Amazon S3 Tables now support up to 100,000 tables per table bucket, an increase from
10,000. Combined with the quota of 100 table buckets per AWS Region, you can now create
up to 10 million tables per Region in an AWS account. The higher quota applies by
default to all accounts at no additional cost. The higher quota helps you scale data
lakes that use many tables, such as platforms that create a table for each tenant,
application, or data source, or workloads that create tables dynamically. You can keep
related tables in a single table bucket and apply bucket-level settings, such as
encryption, access policies, and replication, to all of them, without splitting them
across buckets to stay under the quota. The higher table quota is available in all AWS
Regions where S3 Tables is available. To learn more, visit the Amazon S3 Tables product
page and S3 Tables AWS Regions, endpoints, and service quotas .

### 113. Amazon Aurora DSQL previews always-online upgrade to MVR 2026.1

- **Publisher:** AWS (`aws-whats-new`)
- **URL:** https://aws.amazon.com/about-aws/whats-new/2026/12/aurora-dsql-major-version-upgrades-preview/
- **Published:** 2026-12-08

Amazon Aurora DSQL now offers a preview of Major Version Release 2026.1 (MVR.2026.1), a
new Aurora DSQL major version that features PostgreSQL 18. This preview also introduces
always-online major version upgrades, which move a cluster to a new major version
release while it remains online and accessible. Aurora DSQL is a serverless, distributed
SQL database with PostgreSQL compatibility and active-active multi-Region availability.
During an upgrade, your cluster runs both versions over the same data, and reads and
writes continue throughout. You connect to the new version by naming it in your
connection, test your applications against it, and then make it the cluster's default.
Until you decommission the previous version, you can switch back or cancel the upgrade.
To try the preview, create an ephemeral cluster in the Aurora DSQL console and choose an
early-access feature. Choose Major version upgrades to upgrade a cluster from
MVR.2025.1, or Latest DSQL major version to start a new cluster on MVR.2026.1. Ephemeral
clusters are single-Region and are automatically deleted with their data after a
lifetime of up to 7 days. The preview is available in all AWS Regions where Aurora DSQL
is available, at standard Aurora DSQL pricing. To learn more, see upgrading cluster
versions and early-access features and ephemeral clusters in the Aurora DSQL User Guide.

### 114. Global models, local rivers: our flood forecasting pilot with the WMO

- **Publisher:** Google Research (`google-research-blog`)
- **URL:** https://research.google/blog/global-models-local-rivers-our-flood-forecasting-pilot-with-the-wmo/
- **Published:** 2026-12-08

Climate & Sustainability

### 115. Databricks Expands Middle East Presence with New Office in the UAE

- **Publisher:** Databricks (`databricks-blog`)
- **URL:** https://www.databricks.com/blog/databricks-expands-middle-east-presence-new-office-uae
- **Published:** 2026-12-08

Databricks is opening an office in Abu Dhabi Global Market (ADGM), with a branch...

### 116. NVIDIA Space Computing Platform Expands Computing in Orbit and Accelerates Geospatial Agents

- **Publisher:** NVIDIA (`nvidia-developer-blog`)
- **URL:** https://developer.nvidia.com/blog/nvidia-space-computing-platform-expands-computing-in-orbit-and-accelerates-geospatial-agents/
- **Published:** 2026-12-08

The global space economy is projected to reach $1.8 trillion by 2035, according to
McKinsey &amp; Company. As space-based applications and services expand,...

### 117. How Showpad simplified multi-account networking with Amazon VPC Lattice

- **Publisher:** AWS (`aws-networking-blog`)
- **URL:** https://aws.amazon.com/blogs/networking-and-content-delivery/how-showpad-simplified-multi-account-networking-with-amazon-vpc-lattice/
- **Published:** 2026-12-08

Showpad replaced a complex multi-account networking setup built on AWS Transit Gateway,
Network Load Balancers, and VPC endpoints with Amazon VPC Lattice. Learn how they
standardized service-to-service authentication on AWS SigV4, reduced infrastructure
costs, and built isolated preview environments across more than 100 AWS accounts.

### 118. Amazon ECS now provides Quick Search in the AWS Management Console

- **Publisher:** AWS (`aws-whats-new`)
- **URL:** https://aws.amazon.com/about-aws/whats-new/2026/12/amazon-ecs-console-quick-search/
- **Published:** 2026-12-08

Amazon Elastic Container Service (Amazon ECS) now provides Quick Search in the AWS
Management Console, a single entry point to find any Amazon ECS resource by its ID, ARN,
or name. With this launch, customers can paste an identifier from an alarm, log line, or
stack output and go directly to the resource's detail page without knowing which cluster
it belongs to, reducing the time it takes to locate resources and troubleshoot issues.
Quick Search introduces a search experience that you can open from any Amazon ECS page
with Cmd+K (Ctrl+K on Windows and Linux). As you type, it shows matching services,
clusters, task definitions, capacity providers, and container instances, each labeled by
resource type. You can also paste an ARN, or a task ID from an alarm or a log line, to
go straight to the resource. Recently visited resources appear as soon as you open Quick
Search, and you can navigate results entirely from the keyboard, making it easier to
move from an alert to the resource you need to investigate. Quick Search is available at
no additional charge in all AWS commercial Region. To get started, navigate to Amazon
ECS in the AWS Management Console and press Cmd+K or choose Quick search in the
navigation pane.

### 119. AWS Organizations adds one-time passcode verification for accepting organization invitations

- **Publisher:** AWS (`aws-security-blog`)
- **URL:** https://aws.amazon.com/blogs/security/aws-organizations-adds-one-time-verification-code-to-organization-invitations/
- **Published:** 2026-12-08

Amazon Web Services (AWS) now supports one-time passcode (OTP) verification for
accepting invitations in AWS Organizations. This helps protect your accounts from
unauthorized transfers between organizations. When an invitation requires an OTP,
Organizations sends it to the invited account’s primary email address, and nobody can
accept the invitation until the OTP is entered. For these […]

### 120. Odyssey’s path to real-time world model inference on Amazon EC2 P6-B200

- **Publisher:** AWS (`aws-ml-blog`)
- **URL:** https://aws.amazon.com/blogs/machine-learning/odysseys-path-to-real-time-world-model-inference-on-amazon-ec2-p6-b200/
- **Published:** 2026-12-08

World models demand real-time inference, making latency a product constraint. Learn how
Odyssey, working with AWS Forward Deployed Engineering, closed the performance gap
migrating real-time world model inference from NVIDIA H100 to NVIDIA B200 on Amazon EC2
P6-B200 instances, improving the Blackwell speedup over Hopper from 1.6x to 2.1x.

### 121. Get transcripts in seconds with the new Amazon Transcribe synchronous API

- **Publisher:** AWS (`aws-ml-blog`)
- **URL:** https://aws.amazon.com/blogs/machine-learning/get-transcripts-in-seconds-with-the-new-amazon-transcribe-synchronous-api/
- **Published:** 2026-12-08

Amazon Transcribe now offers a synchronous transcription API, TranscribeAudio. Send a
complete audio file in one request and get the full transcript back in a single response
within seconds, with batch-level accuracy and no job to start, no status to poll, and no
streaming connection to manage.

### 122. How Spokeo built real-time Apache Spark observability on Amazon EMR on EC2

- **Publisher:** AWS (`aws-big-data-blog`)
- **URL:** https://aws.amazon.com/blogs/big-data/how-spokeo-built-real-time-apache-spark-observability-on-amazon-emr-on-ec2/
- **Published:** 2026-12-08

Learn how Spokeo rebuilt real-time Apache Spark observability on Amazon EMR on EC2 after
Ganglia was removed from newer releases, using Apache Spark's GraphiteSink, Telegraf, a
self-hosted Prometheus server, and Amazon Managed Grafana to persist and visualize
cluster, YARN, and application metrics.

### 123. Rethink what’s possible with AWS open source relational databases: Our 2026 innovations

- **Publisher:** AWS (`aws-database-blog`)
- **URL:** https://aws.amazon.com/blogs/database/rethink-whats-possible-with-aws-open-source-relational-databases-our-2026-innovations/
- **Published:** 2026-12-08

In 2026, Amazon Aurora, Amazon RDS, and related AWS services took on more of the work of
growth, scale, and data, so customers can build faster and spend less time on
infrastructure. Explore this year's innovations, from database branching and data groups
to Aurora DSQL, AWS Context, and open data formats, and where we are headed in 2027.

### 124. Viral month data transfer costs on the new AWS Amplify and other hosts

- **Publisher:** AWS (`aws-devops-blog`)
- **URL:** https://aws.amazon.com/blogs/devops/viral-month-data-transfer-costs-on-the-new-aws-amplify-and-other-hosts/
- **Published:** 2026-12-08

This blog post compares what a viral month costs for data transfer and CDN requests on
Amplify Pro Plus, Vercel Pro, Netlify Pro and Firebase Blaze, using list prices for a
team of 5 developers. The example site sends 1 TB in a normal month and 3 TB in a viral
month (10 million and […]

### 125. Protect live streams with forensic watermarking on AWS Elemental MediaLive

- **Publisher:** AWS (`aws-media-blog`)
- **URL:** https://aws.amazon.com/blogs/media/protect-live-streams-with-forensic-watermarking-on-aws-elemental-medialive/
- **Published:** 2026-12-08

Piracy threatens live events the moment they broadcast. Standards-based A/B forensic
watermarking in AWS Elemental MediaLive and AWS Elemental MediaPackage, with Amazon
CloudFront, traces unauthorized redistribution back to a single viewer session within
minutes, with no player-side integration required.

### 126. Amazon Connect Customer supports information extraction for customer emails

- **Publisher:** AWS (`aws-whats-new`)
- **URL:** https://aws.amazon.com/about-aws/whats-new/2026/12/connect-email-extraction/
- **Published:** 2026-12-08

Amazon Connect Customer automatically extracts key details from customer emails and
their attachments so you can prioritize urgent requests, route emails to the right team,
and resolve customer issues faster. The new Information Extraction flow block identifies
the customer's intent, sentiment, and language and captures values you specify, such as
order IDs and application numbers. To get started, describe what to extract under the
Information Extraction tab in the Rules section and use the Information Extraction block
in your inbound flows to act on the extracted values. For example, when a customer
emails about the status of their loan application, the flow routes it by intent to the
loan servicing team. The specialist sees the loan application number, extracted from the
attached loan documents, directly in the agent workspace without opening the attachment.
Amazon Connect Customer email information extraction is available in the US East (N.
Virginia), US West (Oregon), Asia Pacific (Seoul), Asia Pacific (Singapore), Asia
Pacific (Sydney), Asia Pacific (Tokyo), Canada (Central), Europe (Frankfurt), and Europe
(London) regions . To learn more, see the documentation or visit the Amazon Connect
Customer website.

### 127. How CentralSquare builds and tests software with AI-driven development

- **Publisher:** AWS (`aws-ml-blog`)
- **URL:** https://aws.amazon.com/blogs/machine-learning/how-centralsquare-builds-and-tests-software-with-ai-driven-development/
- **Published:** 2026-12-08

CentralSquare Technologies applied the AI-Driven Development Lifecycle across five
hands-on AWS workshops, using Kiro and Claude Code with Anthropic Claude models on
Amazon Bedrock. Learn the practices their engineering teams used to bring AI into real
work, and where the approach did not fit.

### 128. Scale Coding Agents with Amazon Ergo on NVIDIA Vera Rubin and NVIDIA Blackwell

- **Publisher:** NVIDIA (`nvidia-developer-blog`)
- **URL:** https://developer.nvidia.com/blog/scale-coding-agents-with-amazon-ergo-on-nvidia-vera-rubin-and-nvidia-blackwell/
- **Published:** 2026-12-08

Long-running coding tasks require an agent to work across source files, consult
documentation, and repeatedly edit and test its changes. Serving many of these...

### 129. Deploy AI agents with layered, policy-governed isolation using Strands Box on Amazon Bedrock AgentCore runtime

- **Publisher:** AWS (`aws-ml-blog`)
- **URL:** https://aws.amazon.com/blogs/machine-learning/deploy-ai-agents-with-layered-policy-governed-isolation-using-strands-box-on-amazon-bedrock-agentcore-runtime/
- **Published:** 2026-12-08

Strands Box now runs on Amazon Bedrock AgentCore, so you can run your agent in the same
policy-governed sandbox locally and in production. This post walks through building an
agent with the AgentCore CLI, testing it locally, adding a GitHub tool through the
gateway, and deploying it to AgentCore runtime - without the agent ever holding tool
credentials.

### 130. NVIDIA Vera Rubin NVL72 Achieves up to 2x Blackwell Ultra Performance in MLPerf Training v6.1

- **Publisher:** NVIDIA (`nvidia-developer-blog`)
- **URL:** https://developer.nvidia.com/blog/nvidia-vera-rubin-nvl72-achieves-up-to-2x-blackwell-ultra-performance-in-mlperf-training-v6-1/
- **Published:** 2026-12-08

As AI agents tackle increasingly complex workflows, reducing time-to-train is critical
for rapidly iterating on both models and the agents they power. MLPerf...

### 131. Scaling LLM inference faster on Amazon EKS with NVIDIA ModelExpress and EFA

- **Publisher:** AWS (`aws-containers-blog`)
- **URL:** https://aws.amazon.com/blogs/containers/scaling-llm-inference-faster-on-amazon-eks-with-nvidia-modelexpress-and-efa/
- **Published:** 2026-12-08

Scaling a large language model on Amazon EKS means each new replica must download
weights, load them into GPU memory, and compile kernels before serving traffic. This
post shows how NVIDIA ModelExpress shortens replica startup by streaming checkpoints
from Amazon S3 and reusing GPU-resident weights and compilation artifacts between
replicas over EFA.

### 132. Say Hello to 156 New AWS Competency and MSP Partners Added in November

- **Publisher:** AWS (`aws-apn-blog`)
- **URL:** https://aws.amazon.com/blogs/apn/say-hello-to-156-new-aws-competency-and-msp-partners-added-in-november/
- **Published:** 2026-12-08

We are excited to highlight 156 AWS Partners that received new or renewed
specializations in November for our global AWS Competency and AWS Managed Service
Provider (MSP) programs. These designations span workload, solution, and industry, and
help AWS customers identify top AWS Partners that can deliver on core business
objectives. AWS Partners are focused on your success, helping customers take full
advantage of the business benefits AWS has to offer.

### 133. Evaluating GPU Node Health in AI Factories with NVIDIA Health Validation

- **Publisher:** NVIDIA (`nvidia-developer-blog`)
- **URL:** https://developer.nvidia.com/blog/evaluating-gpu-node-health-in-ai-factories-with-nvidia-health-validation/
- **Published:** 2026-12-08

Before assigning a workload to a GPU node or returning a repaired node to service, it’s
essential to evaluate the node’s health. A single unhealthy node can...

### 134. Scaling a coordinated response to critical vulnerabilities

- **Publisher:** OpenAI (`openai-blog`)
- **URL:** https://openai.com/index/vulnerability-response-with-ai
- **Published:** 2026-12-08

Learn how OpenAI uses Codex to coordinate vulnerability response, assess risks across
software products, and test defenses before patches are available.

### 135. Reduce Reference Bias and Improve Splice Junction Detection with NVIDIA Parabricks and DeepSAP

- **Publisher:** NVIDIA (`nvidia-developer-blog`)
- **URL:** https://developer.nvidia.com/blog/reduce-reference-bias-and-improve-splice-junction-detection-with-nvidia-parabricks-and-deepsap/
- **Published:** 2026-12-08

Precision medicine is grounded in understanding how unique genetic signatures can change
in individuals. These changes can occur throughout the central dogma....

### 136. 2026 ISO and CSA STAR certificates now available with two additional services

- **Publisher:** AWS (`aws-security-blog`)
- **URL:** https://aws.amazon.com/blogs/security/2026-iso-and-csa-star-certificates-now-available-with-two-additional-services/
- **Published:** 2026-12-08

Amazon Web Services (AWS) successfully completed an onboarding audit with no findings
for ISO 9001:2015, 27001:2022, 27017:2015, 27018:2019, 27701:2019, 20000-1:2018, and
22301:2019, and Cloud Security Alliance (CSA) STAR Cloud Controls Matrix (CCM) v4.0. EY
Certify Point auditors conducted the audit and reissued the certificates on August 24,
2026. The objective of the audit was to […]

### 137. Amazon RDS for MySQL announces Amazon RDS Extended Support minor versions 5.7.44-rds.20261202 and 8.0.46-rds.20261202

- **Publisher:** AWS (`aws-whats-new`)
- **URL:** https://aws.amazon.com/about-aws/whats-new/2026/12/amazon-rds-mysql-extended-support-minor-5744-8046-rds/
- **Published:** 2026-12-08

Amazon Relational Database Service (RDS) for MySQL announces Amazon RDS Extended Support
minor versions 5.7.44-rds.20261202 and 8.0.46-rds.20261202. For more details, refer to
the Amazon RDS for MySQL release notes . Amazon RDS Extended Support provides up to
three additional years of fixes for critical Common Vulnerabilities and Exposures (CVE)
and bugs beyond a major version's end of standard support date, giving you more time to
upgrade to a new major version. You can upgrade your database using Amazon RDS
Blue/Green Deployments , in-place upgrade, or restore from a snapshot. Learn more about
performing version upgrades in the Amazon RDS User Guide . This release is supported in
all AWS Regions where Amazon RDS for MySQL is available. Learn more about pricing
details at Amazon RDS for MySQL pricing . Amazon RDS for MySQL makes it simple to set
up, operate, and scale MySQL deployments in the cloud. Create or update a fully managed
Amazon RDS database in the Amazon RDS Management Console or by using the AWS Command
Line Interface (AWS CLI).

### 138. Amazon Aurora now supports PostgreSQL 19.0 in the Amazon RDS Database Preview Environment

- **Publisher:** AWS (`aws-whats-new`)
- **URL:** https://aws.amazon.com/about-aws/whats-new/2026/12/amazon-aurora-postgresql-19-rds-database-preview/
- **Published:** 2026-12-08

Starting today, Amazon Aurora PostgreSQL-Compatible Edition 19.0 is available in the
Amazon RDS Database Preview Environment , allowing you to evaluate PostgreSQL 19.0 on
Amazon Aurora PostgreSQL-Compatible Edition. This preview supports the open-source
pg_textsearch extension and data groups . The pg_textsearch extension brings BM25 full-
text ranking to Aurora PostgreSQL, so you can combine BM25 keyword relevance with
pgvector semantic similarity in SQL to build hybrid search for applications such as
retrieval-augmented generation (RAG), where queries often contain exact terms like
product codes or names. Data groups simplify multi-tenancy by letting you encrypt each
tenant’s data with its own AWS KMS key, restore it independently, and move it to a
different cluster in seconds without application changes. PostgreSQL 19.0 introduces the
REPACK command, which unifies and replaces VACUUM FULL and CLUSTER, so you can rebuild a
bloated table using REPACK (CONCURRENTLY) without blocking reads or writes. Autovacuum
can now vacuum a&nbsp;table’s indexes in parallel and prioritizes tables using a scoring
system, exposed in the new pg_stat_autovacuum_scores view, so routine maintenance scales
better on large databases. The new pg_plan_advice and pg_stash_advice modules let you
guide query planner decisions. Refer to the PostgreSQL community announcement for more
details. Amazon RDS Database Preview Environment DB clusters are retained for a maximum
period of 60 days and are automatically deleted after the retention period, along with
their backups and snapshots. A snapshot created in the Preview Environment cannot be
copied to a production environment. You can use the PostgreSQL dump and load
functionality to import or export your databases from the Preview Environment. Amazon
RDS Database Preview Environment DB clusters are priced as per the pricing in the US
East (Ohio) Region.

### 139. AWS Direct Connect announces 100G expansion near Paris, France

- **Publisher:** AWS (`aws-whats-new`)
- **URL:** https://aws.amazon.com/about-aws/whats-new/2026/12/aws-direct-connect-digitalrealty-paris
- **Published:** 2026-12-08

Today, AWS announced the expansion of 10 Gbps and 100 Gbps dedicated connections with
MACsec encryption capabilities at the existing AWS Direct Connect location in the
Digital Realty PAR7 data center near Paris, France. You can now establish private,
direct network access to all public AWS Regions (except those in China), AWS GovCloud
Regions, and AWS Local Zones from this location. The Direct Connect service enables you
to establish a private, physical network connection between AWS and your data center,
office, or colocation environment. These private connections can provide a more
consistent network experience than those made over the public internet.&nbsp; For more
information on the over 150 Direct Connect locations worldwide, visit the locations
section of the Direct Connect product detail pages . Or, visit our getting started page
to learn more about how to purchase and deploy Direct Connect.

### 140. Building a bug-fixing agent that proves its patches and gets better as it learns

- **Publisher:** Google Cloud (`google-cloud-blog`)
- **URL:** https://cloud.google.com/blog/topics/systems/bugfixagent-uses-gemini-to-automate-patch-remediation-at-scale/
- **Published:** 2026-12-08

Authors: Bill Jia, VP Engineering; Ting Liu, VP Engineering Fellow; Daniel Jacobson,
Product Manager Finding software bugs automatically only helps if engineering teams can
land fixes just as fast. In a recent post on securing infrastructure code with agentic
AI , the Google AI &amp; Infrastructure team shared how we pair continuous pre-submit
scanning in Mantis with specialized triage systems to catch vulnerabilities early, and
use automated bug-fix agents to close the loop. Behind that remediation step is an
internal system we call BugFixAgent, built on Gemini models to turn security findings,
sanitizer crashes, and production crash reports into tested, review-ready code changes.
Through steady iteration, BugFixAgent now produces a buildable, check-passing change for
the vast majority of bugs it tackles, and generated patches already resolve a
significant number of issues. Generating a plausible code diff is straightforward;
earning the trust of reviewers in a large production codebase is much harder. Reviewers
need proof that a proposed patch actually resolves the defect without breaking callers,
avoids subtle recurring traps, and follows local team conventions that rarely live in a
single source file. Three mechanisms in BugFixAgent help build reviewer confidence: bi-
directional unit tests that prove every fix, a curated knowledge store that captures
lessons from past runs, and repository bindings that enforce team-specific rules.
Proving every fix with bi-directional unit tests Fuzzer and sanitizer bugs usually
arrive with a deterministic reproduction command that our pipeline can run before and
after patching. Unfortunately, static security findings and production crash reports
rarely come with an executable reproducer. For those bugs, verification depends on the
regression test generated alongside the fix. Asking a model to write both the code fix
and the unit test introduces a quiet failure mode: A newly added test can compile and
pass trivially without ever exercising the defective code path! To automatically catch
these sorts of vacuous tests, the system wraps a patch submission in a single
deterministic verification gate. When the solving loop proposes a patch and unit test,
the submission tool runs a static analysis, invokes an independent critic pass in a
clean context to check that its logic is sound before spending build-server compute,
compiles the target, and runs the test in both directions: Forward check with the fix
applied: Confirms the code compiles cleanly and that both existing tests and the new
regression test pass. Reverse check with the fix reverted: Automatically reverts the
code edit while keeping the new regression test in place, then reruns the test against
the unpatched baseline to confirm it fails. If a new test passes in both directions, the
gate flags a vacuous pass and returns structured failure feedback into the active
session so the next attempt tightens the test or revises the patch within a bounded
retry budget. Once a patch clears bi-directional verification and repository
presubmission checks, BugFixAgent routes it to team code review. Engineers can merge the
change directly or leave inline review comments that trigger targeted follow-up
revisions. At the end of the day, no change lands without the team approving it.
Learning from past mistakes with a curated knowledge store Bi-directional tests prove a
single patch resolves its targeted defect, yet verification alone cannot stop a
stateless workflow from repeating subtle architectural mistakes across separate bugs. In
a large codebase, distinct bug reports often hit the same underlying engineering traps.
For example, on one storage bug that involved unvalidated delimiter characters in lookup
keys, an initial patch escaped the delimiter string rather than rejecting invalid input
at ingestion. Reviewers flagged that escaping silently altered key formatting and broke
historical lookups. Without persisted learning, future runs on similar

### 141. The ultimate Nano Banana 3 prompting guide

- **Publisher:** Google Cloud (`google-cloud-blog`)
- **URL:** https://cloud.google.com/blog/products/ai-machine-learning/ultimate-prompting-guide-for-nano-banana/
- **Published:** 2026-12-08

Creativity starts with a prompt. Our earlier guide shared best practices for creating
compelling images with Nano Banana 2 and Nano Banana Pro. Now, Nano Banana 3 is our best
image model yet, built to give creatives more precision and control, including
understanding individual objects, depth layers, typography, and brand details inside an
image. Below are the prompting formulas, workflows, and visual examples that work best,
plus a quick refresher on the basics at the end if you’re new to Nano Banana. Note: This
guide covers the full set of capabilities available in Nano Banana 3. Depending on the
tool you use, some features and settings may vary. If you are building directly with the
API, see the developer's guide to Nano Banana 3. What you'll learn in this guide: What's
new in Nano Banana 3 and capabilities at a glance Prompting basics for beginners Four
habits for writing reliable prompts using Nano Banana 3 Step-by-step frameworks for
every new capability Quick fixes for common issues What's new in Nano Banana 3 Nano
Banana 3 understands the individual objects, surfaces, and text inside an image: Precise
edits: Edit specific regions by prompt, by adding visual annotations (circles, arrows,
or callouts) directly on the image, or with a mask that locks everything outside it.
Transparent cutouts: Generate die-cut stickers, brand logos, and isolated products or
pull individual products straight out of a photoshoot, on true transparency. Layer
decomposition: Break down any image or finished ad into a clean background and separate
transparent layers you can rearrange, edit, or animate. Layered SVG with editable text:
Output ads, posters, and slides with live editable text and movable image layers so you
can update headlines or stats without regenerating. Color and font control: Apply HEX
colors (such as #1626C7), match named or uploaded reference fonts, wrap labels onto 3D
packaging, and combine multiple reference images. Long editing sessions: Keep faces,
products, and room geometry steady across long editing sessions without quality
drifting. Up to 8K and real-world grounding: Native 1K and 2K generation, with upscaling
to 2K, 4K, and 8K , and ground visuals in web search, video, or PDFs. Capabilities at a
glance Check the official Nano Banana 3 documentation for the latest details: Inputs:
Text, multiple reference images (PNG, JPEG, WEBP, HEIC, HEIF), videos (MP4 or YouTube
links), and PDFs. Outputs: Standard images, transparent PNG cutouts (with full-range
alpha transparency for soft shadows and fine edges), multi-layer PNG stacks, and layered
SVGs with editable text. Sizes and aspect ratios: 1K, 2K, 4K, and 8K, across 14 preset
ratios (including 1:1, 4:5, 16:9, 9:16, 21:9, and ultra-wide or tall banners) plus
custom ratios like 2:1. Thinking levels: Use minimal for fast drafts, medium (default)
for everyday work, and high for dense text, fine details, complex layouts, and aligned
layer decomposition. Grounding and trust: Grounded in the Gemini model’s real-world
knowledge and web search. Generated images carry an imperceptible SynthID watermark and
C2PA Content Credentials. New to Nano Banana? The prompting basics Five fundamentals
make every generation sharper from turn one: Write a narrative scene, not keywords:
Follow [Subject] + [Action] + [Location/context] + [Composition] + [Style/specs] : "A
matte ceramic espresso cup with a thin gold rim, steam rising from fresh crema, resting
solidly on a travertine counter in morning window light. Low angle, cup in the left
third with clean space on the right for copy." Use a photographer's brief for realism:
Name the camera, lens, film stock, light, and imperfect texture, plus a short avoid
list: "Shot on a medium-format 6x7 film camera, 105mm lens, warm 400-speed color
negative film, natural window light. Visible skin pores, natural fabric weave, and
creases. Avoid: airbrushed skin, HDR, CGI sheen, stock-photo posing." Direct lighting
and mood like a creative director: Changing

### 142. Agentic CCaaS: The new category for contact center platforms, and why it matters

- **Publisher:** AWS (`aws-contact-center-blog`)
- **URL:** https://aws.amazon.com/blogs/contact-center/agentic-ccaas-the-new-category-for-contact-center-platforms-and-why-it-matters/
- **Published:** 2026-12-08

For nearly a decade, contact center as a service (CCaaS) platforms were judged on the
same few things: uptime, channel coverage, and cost per agent seat. Those capabilities
are now table stakes. As AI agents take on more customer conversations, a new question
matters more: can the platform coordinate work across AI agents, human agents, […]

### 143. Foundry hosted agents: run coding harnesses like OpenCode and Pi

- **Publisher:** Microsoft (`microsoft-foundry-devblog`)
- **URL:** https://devblogs.microsoft.com/foundry/coding-harnesses-hosted-agents/
- **Published:** 2026-12-08

Run an open-source coding harness such as OpenCode or Pi as a Microsoft Foundry hosted
agent, calling Foundry models directly with the agent's own Entra identity, with no AI
gateway and no API key. Every session gets its own sandbox and keeps its home folder.
Tested end to end on December 3, 2026. The post Foundry hosted agents: run coding
harnesses like OpenCode and Pi appeared first on Microsoft Foundry Blog .

### 144. Nano Banana 3 brings precise creative control to your images

- **Publisher:** Google DeepMind (`google-deepmind-blog`)
- **URL:** https://deepmind.google/blog/nano-banana-3-brings-precise-creative-control-to-your-images/
- **Published:** 2026-12-08

(no summary in feed)

### 145. AWS Organizations introduces one-time passcode verification for accepting account invitations

- **Publisher:** AWS (`aws-whats-new`)
- **URL:** https://aws.amazon.com/about-aws/whats-new/2026/12/aws-orgs-one-time-passcode-verification/
- **Published:** 2026-12-08

AWS Organizations now supports one-time passcode (OTP) verification for accepting
account invitations. With OTP verification, an account joins an organization only after
someone with access to the account's primary email address approves the invitation. This
helps protect your accounts from unauthorized transfers between organizations.
Previously, any IAM principal in an invited account with the
organizations:AcceptHandshake permission could accept an invitation on its own. With
this launch, when an invitation requires an OTP verification, AWS Organizations sends an
OTP to the invited account's primary (root user) email address, and the invitee must
enter it in the AWS Management Console or via the AcceptHandshake API to complete the
transfer. When an OTP is required, an IAM permission alone is not sufficient to accept
the invitation; the account owner's email acts as an out-of-band second factor. This is
especially valuable for customers securely managing large, multi-account estates and for
account migrations between organizations. This feature is available in the US East (N.
Virginia) Region. To learn more, see Accepting or declining account invitations with AWS
Organizations and AWS Organizations adds one-time passcode verification to organization
invitations .

### 146. AWS Security Token Service (AWS STS) now supports additional controls for OpenID Connect (OIDC) federation via the AssumeRoleWithWebIdentity API

- **Publisher:** AWS (`aws-whats-new`)
- **URL:** https://aws.amazon.com/about-aws/whats-new/2026/12/sts-oidc-federation-controls/
- **Published:** 2026-12-08

AWS Security Token Service (AWS STS) now supports additional controls for OpenID Connect
(OIDC) federation via the AssumeRoleWithWebIdentity API. With these controls, your
identity provider (IdP) can control which IAM roles a federated principal can assume,
and set the name and maximum duration of the resulting role session. Your IdP applies
these controls by including new AWS namespaced claims in the OIDC tokens it issues. AWS
STS evaluates these claims during AssumeRoleWithWebIdentity API calls to ensure that the
requested IAM role is authorized by your IdP and that the resulting role session uses
the name and maximum duration your IdP specifies. These claims are optional, and
existing integrations continue to work without changes. This capability is available in
all AWS commercial Regions, the AWS GovCloud (US) Regions, the China Regions, and the
AWS European Sovereign Cloud (Germany) Region. To learn more, see
AssumeRoleWithWebIdentity API Reference and Available keys for AWS STS in the IAM User
Guide.

### 147. AWS HealthOmics now supports flexible accelerator selection

- **Publisher:** AWS (`aws-whats-new`)
- **URL:** https://aws.amazon.com/about-aws/whats-new/2026/12/healthomics-flexible-accelerator-selection/
- **Published:** 2026-12-08

AWS HealthOmics private workflows now support flexible accelerator selection, allowing
you to specify multiple accelerator types and a range of&nbsp;resource requirements for
a task, rather than a single accelerator type and size. This allows HealthOmics to
search a broader set of instances, increasing the speed at which your task is placed on
an instance.&nbsp; AWS HealthOmics is a HIPAA-eligible service that helps healthcare and
life sciences customers accelerate scientific breakthroughs with fully managed
bioinformatics workflows. With flexible accelerator selection, you can specify multiple
compatible accelerator types and instance sizes using vCPU and memory ranges, as well as
any disks requirement you set.&nbsp;HealthOmics will search every matching instance type
simultaneously and run the task on the first available match, rather than searching
sequentially in the cost-based or generation-based order of the predefined accelerator
bundles that HealthOmics offers. Researchers and bioinformaticians running accelerator-
intensive pipelines, such as variant calling, protein modeling, or whole genome
sequencing (WGS), can use flexible accelerator selection to reduce time spent diagnosing
and resubmitting runs due to accelerator constraints and keep production workflows
running. Flexible accelerator selection is available for WDL and Nextflow workflows in
all AWS Regions where AWS HealthOmics is available: US East (N. Virginia, Ohio), US West
(Oregon), Europe (Frankfurt, Ireland, London), Israel (Tel Aviv), and Asia Pacific
(Singapore, Seoul, Tokyo). To learn more, see flexible accelerator selection in the AWS
HealthOmics User Guide.

### 148. Amazon S3 Tables now support CloudWatch metrics for table replication

- **Publisher:** AWS (`aws-whats-new`)
- **URL:** https://aws.amazon.com/about-aws/whats-new/2026/12/s3-tables-cloudwatch-metrics/
- **Published:** 2026-12-08

Amazon S3 Tables now support Amazon CloudWatch metrics for table replication, so you can
track how up to date each replica table is, with metrics updated every minute. With
Amazon S3 Tables replication metrics, you can now track replication latency, table
updates pending replication, and whether table updates replicated successfully. You can
view replication metrics for a single table, or aggregated across a namespace or table
bucket. You can also set CloudWatch alarms to notify you when a metric crosses a
threshold you choose. Replication metrics are available in all AWS Regions where S3
Tables replication is available. You can turn them on for each replication destination
using the Amazon S3 console, AWS SDKs, S3 Tables API, or AWS CLI, and standard
CloudWatch charges apply. To learn more, see the S3 Tables product page , Replicating S3
Tables in the Amazon S3 User Guide, and Amazon CloudWatch pricing .

### 149. Perplexity builds and secures AI search with Codex and Daybreak

- **Publisher:** OpenAI (`openai-blog`)
- **URL:** https://openai.com/business/customer-stories/perplexity-builds-and-secures-codex
- **Published:** 2026-12-08

See how Perplexity users complete complex tasks with GPT-6 Astra and GPT-6 Sol, while
its engineers build software with Codex and Daybreak.

### 150. Millennium expands access to OpenAI models and expertise

- **Publisher:** OpenAI (`openai-blog`)
- **URL:** https://openai.com/index/millennium-expands-openai-access
- **Published:** 2026-12-08

Millennium is expanding access to ChatGPT and Codex under a multiyear agreement. OpenAI
engineers will continue working with the investment firm’s teams.

### 151. Simplifying network operations with AWS Ops Agent for networking

- **Publisher:** AWS (`aws-networking-blog`)
- **URL:** https://aws.amazon.com/blogs/networking-and-content-delivery/simplifying-network-operations-with-aws-ops-agent-for-networking/
- **Published:** 2026-12-08

AWS Ops Agent for networking is now in preview. Add a Networking specialist to AWS Ops
Agent to operate your network across the accounts and Regions you choose: understand how
it is connected, keep it secure and resilient, and find the cause when something goes
wrong. This post explains how the specialist works and how to get started.

### 152. Post-quantum SSH on the Hub

- **Publisher:** Hugging Face (`huggingface-blog`)
- **URL:** https://huggingface.co/blog/ssh-post-quantum
- **Published:** 2026-12-08

(no summary in feed)

### 153. Simplify single sign-on to Amazon Redshift with trusted identity propagation for IAM federation

- **Publisher:** AWS (`aws-big-data-blog`)
- **URL:** https://aws.amazon.com/blogs/big-data/simplify-single-sign-on-to-amazon-redshift-with-trusted-identity-propagation-for-iam-federation/
- **Published:** 2026-12-07

Amazon Redshift now supports single sign-on through your existing IAM federation (Okta,
Microsoft Entra ID, Ping) using trusted identity propagation. Turn it on once in IAM,
and each user signs in as themselves, with per-user auditing, automatic user creation,
and group-based access, and no Amazon Redshift IAM Identity Center application to
manage.

### 154. Run Global Kilometer-Scale Weather Simulations with 50x More Energy Efficiency

- **Publisher:** NVIDIA (`nvidia-developer-blog`)
- **URL:** https://developer.nvidia.com/blog/run-global-kilometer-scale-weather-simulations-with-50x-more-energy-efficiency/
- **Published:** 2026-12-07

Thunderstorms, squall lines, and the eyewalls of tropical cyclones are a few kilometers
across, yet they produce much of the world’s extreme rain. They also...

### 155. Deflection is dead. The handoff is next: Introducing Resolutions in Connect Customer

- **Publisher:** AWS (`aws-contact-center-blog`)
- **URL:** https://aws.amazon.com/blogs/contact-center/deflection-is-dead-the-handoff-is-next/
- **Published:** 2026-12-07

You notice two identical charges on your card statement. Same merchant, same amount,
same day. It’s a straightforward one, so you send your bank a quick email. Calm,
reasonable. An automatic reply lands a few seconds later: thanks for reaching out,
someone will get back to you. Four days pass. Nothing. You open chat. The […]

### 156. Amazon MSK Express brokers now support Apache Kafka DeleteRecords API

- **Publisher:** AWS (`aws-whats-new`)
- **URL:** https://aws.amazon.com/about-aws/whats-new/2026/12/msk-express-deleterecords-api/
- **Published:** 2026-12-07

Amazon Managed Streaming for Apache Kafka ( Amazon MSK ) now supports the DeleteRecords
API on Express brokers. DeleteRecords API allows applications to delete records before a
specified offset in a topic partition. This allows customers to reduce storage costs by
removing data that has been consumed by downstream applications. MSK Express Brokers are
designed to deliver up to 3x more throughput per broker, scale up to 20x faster, and
reduce recovery time by 90% compared to Standard Brokers running Apache Kafka. With this
launch, customers can now use Kafka Streams applications on Express to purge processed
data from repartition topics. These applications can clean up that data as required,
preventing unnecessary data accumulation and storage charges. DeleteRecords API support
is available for new and existing clusters in all AWS Regions where Express brokers are
available, at no additional cost. You can use the API through existing Kafka tools,
including kafka-delete-records.sh. To learn more, see the Amazon MSK Developer Guide .

### 157. Orchestrate back-office work with Resolutions on Amazon Connect Customer

- **Publisher:** AWS (`aws-contact-center-blog`)
- **URL:** https://aws.amazon.com/blogs/contact-center/orchestrate-back-office-work-with-resolutions-on-amazon-connect-customer/
- **Published:** 2026-12-07

Level: Intermediate (200) · Amazon Connect Customer · Technical How-to Introduction Most
customer issues don’t end when the call does. A disputed transaction, an insurance
claim, a delayed refund: each kicks off work that happens after the conversation.
Someone logs into a payments system, emails a third party, checks a policy elsewhere,
and resolves it […]

### 158. Build Tool-Calling Parsers in Rust with AI Agents

- **Publisher:** NVIDIA (`nvidia-developer-blog`)
- **URL:** https://developer.nvidia.com/blog/build-tool-calling-parsers-in-rust-with-ai-agents/
- **Published:** 2026-12-07

A tool call can arrive in pieces, an argument can be cut short, or model-specific markup
can leak into the answer. A frontend parser turns that output, received...

### 159. Hosted agents on your own AKS cluster, in public preview

- **Publisher:** Microsoft (`microsoft-foundry-devblog`)
- **URL:** https://devblogs.microsoft.com/foundry/hosted-agents-on-your-own-aks-public-preview/
- **Published:** 2026-12-07

Hosted agents in Foundry Agent Service can now be deployed to your own Azure Kubernetes
Service (AKS) cluster, in public preview. Foundry manages and invokes the agents with
the same APIs, azd flow and endpoint; the compute runs on your cluster. Here's how it
works and how to get started. The post Hosted agents on your own AKS cluster, in public
preview appeared first on Microsoft Foundry Blog .

### 160. Introducing training, model deployment, and observability capabilities for SageMaker HyperPod EKS in SageMaker Studio

- **Publisher:** AWS (`aws-ml-blog`)
- **URL:** https://aws.amazon.com/blogs/machine-learning/introducing-training-model-deployment-and-observability-capabilities-for-sagemaker-hyperpod-eks-in-sagemaker-studio/
- **Published:** 2026-12-07

Amazon SageMaker HyperPod now brings training job submission, model deployment, and
observability into Amazon SageMaker Studio. Data scientists can submit PyTorch and Ray
training jobs, deploy models, and diagnose workloads through single-page forms and
embedded metrics and logs, without writing Kubernetes manifests or running kubectl
commands.

### 161. Introducing public DNS fallback for Amazon Route 53 private hosted zones

- **Publisher:** AWS (`aws-networking-blog`)
- **URL:** https://aws.amazon.com/blogs/networking-and-content-delivery/introducing-public-dns-fallback-for-amazon-route-53-private-hosted-zones/
- **Published:** 2026-12-07

Amazon Route 53 private hosted zones now support public DNS fallback. Keep only your
private records in the zone and let every other name in the domain resolve from public
DNS instead of returning NXDOMAIN. This post explains how it works with VPC Resolver and
Resolver DNS Firewall, and walks through a test scenario for split-horizon DNS.

### 162. Tactical edge integration at scale

- **Publisher:** AWS (`aws-public-sector-blog`)
- **URL:** https://aws.amazon.com/blogs/publicsector/tactical-edge-integration-at-scale/
- **Published:** 2026-12-07

At the Department of Defense's T-REX 26-3 experiment, AWS used Fanout, a data broker for
the tactical edge, to connect 44 vendor systems across 82 channels and three sites. This
first post in the series shows how small, protocol-agnostic adapters bring new data
domains onto a shared operating picture under DDIL conditions.

### 163. Using ML-KEM keys in AWS KMS to replace RSA encryption

- **Publisher:** AWS (`aws-security-blog`)
- **URL:** https://aws.amazon.com/blogs/security/using-ml-kem-keys-in-aws-kms-to-replace-rsa-encryption/
- **Published:** 2026-12-07

Many applications encrypt data keys and other secrets with an RSA key in AWS Key
Management Service (AWS KMS). This post shows you how to help protect those secrets with
a quantum-resistant alternative. AWS KMS is a managed service for creating and
controlling the cryptographic keys that protect your data. It now supports Module-
Lattice-Based Key-Encapsulation […]

### 164. AWS Direct Connect announces new location near Columbus, Ohio

- **Publisher:** AWS (`aws-whats-new`)
- **URL:** https://aws.amazon.com/about-aws/whats-new/2026/12/aws-direct-connect-edged-columbus/
- **Published:** 2026-12-07

Today, AWS announced a new AWS Direct Connect location at the Edged data center near
Columbus, Ohio. This is the second Direct Connect location in Ohio.&nbsp;From this
location, you can establish private, direct network access to all public AWS Regions
(except those in China), AWS GovCloud (US) Regions, and AWS Local Zones. The site offers
dedicated 10 Gbps and 100 Gbps connections, with MACsec encryption available. Direct
Connect lets you establish a private, physical network connection between AWS and your
data center, office, or colocation environment. These connections can provide a more
consistent network experience than the public internet. For more information on the over
150 Direct Connect locations worldwide, visit the locations section of the Direct
Connect product detail pages . Or, visit our getting started page to learn more about
how to purchase and deploy Direct Connect.

### 165. AWS Quick introduces usage datasets for organization-wide observability

- **Publisher:** AWS (`aws-whats-new`)
- **URL:** https://aws.amazon.com/about-aws/whats-new/2026/12/aws-quick-introduces-usage-datasets-organization-wide-observability/
- **Published:** 2026-12-07

AWS Quick now provides usage datasets that help administrators monitor adoption and
resource consumption across their organization. With usage datasets, administrators can
understand who uses Quick, how usage compares across desktop and web, how agent hours
are consumed by service, and how users rate responses. This gives organizations the
visibility they need for usage reporting, resource planning, and internal cost
allocation. A guided, open source setup script delivers Quick usage logs to an Amazon S3
bucket in the customer's AWS account. The script creates four Quick datasets for chat
activity, agent hours, feedback, and index usage, and an optional starter dashboard with
daily refresh. Administrators can ask questions about usage in natural language in Quick
chat or explore the dashboard. Only the dataset owner can view the data until the
datasets and dashboard are shared with authorized users and groups. Additional setup
scripts extend the datasets with Kiro per-user activity reports and organizational
attributes from AWS IAM Identity Center. Organizations can view Quick and Kiro adoption
together and analyze Quick usage by division, department, and cost center. Usage
datasets are available for Quick Enterprise and Professional subscriptions in all AWS
Regions where AWS Quick is available. Standard charges apply for Amazon Athena, Amazon
S3, Amazon CloudWatch Logs, and SPICE capacity. To get started, read the blog post or
visit the setup guide on GitHub .

### 166. Announcing Azure Speech LLM 11-2026: 103 Languages Across 166 Locales

- **Publisher:** Microsoft (`microsoft-foundry-devblog`)
- **URL:** https://devblogs.microsoft.com/foundry/announcing-azure-ai-speech-llm-11-2026/
- **Published:** 2026-12-07

Azure Speech LLM 11-2026 expands multilingual transcription to 103 languages across 114
locales, with faster processing and improved recognition. The post Announcing Azure
Speech LLM 11-2026: 103 Languages Across 166 Locales appeared first on Microsoft Foundry
Blog .

### 167. AWS HealthOmics now supports up to 60K run parameters

- **Publisher:** AWS (`aws-whats-new`)
- **URL:** https://aws.amazon.com/about-aws/whats-new/2026/12/aws-healthomics-run-parameters-by-reference/
- **Published:** 2026-12-07

AWS HealthOmics now supports specifying run parameters by reference using a JSON file
stored in Amazon S3, enabling you to start runs with up to 60,000 Amazon S3 URIs and 100
MiB in total. This lets you process large cohorts and population-scale studies in a
single run, without splitting inputs across multiple runs or restructuring your
workflow. AWS HealthOmics is a HIPAA-eligible service that helps healthcare and life
sciences customers accelerate scientific breakthroughs at scale with fully managed
bioinformatics workflows. Inline run parameters are limited to 256 KB, which constrains
runs that list hundreds or thousands of input files. With this launch, you can store
your parameters in a JSON file in Amazon S3 and reference that file when you start a
run. A parameters file can reference up to 60,000 Amazon S3 URIs across up to 100
buckets and works with Nextflow, WDL, and CWL workflows. HealthOmics validates the file
before any tasks start, so you can catch input errors early and avoid wasted compute.
Run parameters by reference is now available in all regions where AWS HealthOmics is
available: US East (N. Virginia, Ohio), US West (Oregon), Europe (Frankfurt, Ireland,
London), Israel (Tel Aviv), and Asia Pacific (Singapore, Seoul, Tokyo). To get started,
see Specify run parameters by reference in the AWS HealthOmics User Guide.

### 168. How to Optimize NVFP4 Attention on NVIDIA RTX Blackwell Through Register Recycling

- **Publisher:** NVIDIA (`nvidia-developer-blog`)
- **URL:** https://developer.nvidia.com/blog/how-to-optimize-nvfp4-attention-on-nvidia-rtx-blackwell-through-register-recycling/
- **Published:** 2026-12-07

Attention can be a major bottleneck when serving world foundation models, where long
sequences make inference computationally demanding. On NVIDIA Hopper and...

### 169. AWS HealthOmics now supports runtime Nextflow configuration

- **Publisher:** AWS (`aws-whats-new`)
- **URL:** https://aws.amazon.com/about-aws/whats-new/2026/12/aws-healthomics-runtime-nextflow-configuration/
- **Published:** 2026-12-07

AWS HealthOmics now supports Nextflow configuration for private workflows at run time,
enabling you to customize settings such as task retry strategies, resource allocations,
and process directives at run time. With runtime Nextflow configuration, you can iterate
faster and adapt a single Nextflow workflow to different datasets, cost targets, and
operational requirements. AWS HealthOmics is a HIPAA-eligible service that helps
healthcare and life sciences customers accelerate scientific breakthroughs at scale with
fully managed bioinformatics workflows.&nbsp; With runtime Nextflow configuration, you
can provide a Nextflow configuration at run time that overrides matching settings in
your workflow definition. You can tune execution behavior across runs without creating
new workflow versions including retry behavior for transient failures, per task resource
allocations such as CPU, disk, and memory, and process directives that shape how
individual tasks run. You can also quickly adopt new HealthOmics capabilities such as
ephemeral disk size and resource fallback as they become available, all from runtime
configuration instead of editing your workflow definition. Runtime Nextflow
configuration is now available in all AWS Regions where AWS HealthOmics is available: US
East (N. Virginia, Ohio), US West (Oregon), Europe (Frankfurt, Ireland, London), Israel
(Tel Aviv), and Asia Pacific (Singapore, Seoul, Tokyo). To learn more, visit the
Nextflow specifics documentation.&nbsp;

### 170. Introducing Agent Tokenomics Framework: govern and optimize agentic AI costs on Amazon Bedrock AgentCore

- **Publisher:** AWS (`aws-opensource-blog`)
- **URL:** https://aws.amazon.com/blogs/opensource/introducing-agent-tokenomics-framework-govern-and-optimize-agentic-ai-costs-on-amazon-bedrock-agentcore/
- **Published:** 2026-12-07

As organizations move agentic AI workloads from pilot to production, token cost becomes
hard to control and even harder to explain. AI agents work through multi-step reasoning
loops, repeated tool calls, and a growing context. Each step spends tokens, the cost
compounds across every session, and small inefficiencies in your agents’ behavior repeat
across thousands […]

### 171. High-performance document and image search using a multi-tiered cache with Amazon Bedrock AgentCore and Amazon ElastiCache

- **Publisher:** AWS (`aws-ml-blog`)
- **URL:** https://aws.amazon.com/blogs/machine-learning/high-performance-document-and-image-search-using-a-multi-tiered-cache-with-amazon-bedrock-agentcore-and-amazon-elasticache/
- **Published:** 2026-12-07

Conversational document agents re-download, re-extract, and re-invoke vision models on
every follow-up question, even when the document has not changed. This post builds a
multi-tiered cache on Amazon Bedrock AgentCore and Amazon ElastiCache that processes
each document once and serves every follow-up turn from cache at sub-millisecond
latency.

### 172. Introducing Splunk SecOps on AWS: Agentic SecOps, built for AWS

- **Publisher:** AWS (`aws-security-blog`)
- **URL:** https://aws.amazon.com/blogs/security/introducing-splunk-secops-on-aws-agentic-secops-built-for-aws/
- **Published:** 2026-12-07

AWS customers already have strong security tooling. Amazon GuardDuty watches for
threats, AWS Security Hub centralizes findings and posture, AWS CloudTrail records API
activity across your accounts, and Amazon CloudWatch tracks operational health.
Together, these services cover threat detection, compliance, and incident investigation
across a wide range of workloads. The problem is what happens next. […]

### 173. AWS HealthOmics introduces custom S3 prefixes for run outputs

- **Publisher:** AWS (`aws-whats-new`)
- **URL:** https://aws.amazon.com/about-aws/whats-new/2026/12/aws-healthomics-custom-output-prefixes/
- **Published:** 2026-12-07

Today, AWS HealthOmics adds custom output prefixes, giving you control over where run
outputs land in Amazon S3. This simplifies integration of run outputs into downstream
systems, eliminating the need to move files after a run completes. AWS HealthOmics is a
HIPAA-eligible service that helps healthcare and life sciences customers accelerate
scientific breakthroughs at scale with fully managed bioinformatics workflows. By
default, HealthOmics organizes run outputs under additional prefixes, including a run
identifier, within the Amazon S3 output URI you specify when you start a run. This
prevents runs that share the same output URI from overwtiting one another.'s outputs.
With custom output prefixes, you can choose to omit these default prefixes, so outputs
land exactly where your pipelines and analysis tools expect them.&nbsp; Custom output
prefixes is available across all three supported workflow languages: Nextflow, WDL, and
CWL and in all AWS Regions where AWS HealthOmics is available: US East (N. Virginia,
Ohio), US West (Oregon), Europe (Frankfurt, Ireland, London), Israel (Tel Aviv), and
Asia Pacific (Singapore, Seoul, Tokyo). To learn more, visit the AWS HealthOmics run
outputs documentation.

### 174. Unify multi-service authentication for AI agents with AgentCore Gateway

- **Publisher:** AWS (`aws-ml-blog`)
- **URL:** https://aws.amazon.com/blogs/machine-learning/unify-multi-service-authentication-for-ai-agents-with-agentcore-gateway/
- **Published:** 2026-12-07

If you build AI agents that reach multiple backend services, you juggle a different
credential for each one. Amazon Bedrock AgentCore Gateway unifies them behind a single
MCP endpoint using three outbound authentication strategies (3LO, 2LO, and IAM), so your
agent code handles no credentials.

### 175. Resolve collation conflicts: Consolidate SQL Server on Amazon RDS, Part 1

- **Publisher:** AWS (`aws-database-blog`)
- **URL:** https://aws.amazon.com/blogs/database/resolve-collation-conflicts-consolidate-sql-server-on-amazon-rds-part-1/
- **Published:** 2026-12-07

Consolidating multiple SQL Server instances onto one Amazon RDS for SQL Server instance
cuts licensing costs but introduces collation conflicts. Part 1 of this two-part series
explains why these conflicts occur, reproduces them in a hands-on lab, and shows how to
choose the right server collation before you migrate.

### 176. Resolve collation conflicts: Consolidate SQL Server on Amazon RDS, Part 2

- **Publisher:** AWS (`aws-database-blog`)
- **URL:** https://aws.amazon.com/blogs/database/resolve-collation-conflicts-consolidate-sql-server-on-amazon-rds-part-2/
- **Published:** 2026-12-07

Collation conflicts are a common blocker when you consolidate SQL Server databases onto
Amazon RDS for SQL Server. In this second post of the series, you fix those conflicts
with five strategies, from quick workarounds to permanent column realignment, then
measure their performance impact and verify the result.

### 177. Navigating the EU AI Act’s high-risk rules with Amazon Bedrock

- **Publisher:** AWS (`aws-industries-blog`)
- **URL:** https://aws.amazon.com/blogs/industries/navigating-the-eu-ai-acts-high-risk-rules-with-amazon-bedrock/
- **Published:** 2026-12-07

The EU AI Act's high-risk rules name specific financial services use cases. This post
helps you scope which of your use cases are high-risk under Annex III, determine whether
you are a provider or deployer, and map each obligation to concrete Amazon Bedrock
capabilities ahead of the December 2027 deadline.

### 178. Reduce Amazon EMR and Amazon MWAA debugging time with custom agent skills

- **Publisher:** AWS (`aws-big-data-blog`)
- **URL:** https://aws.amazon.com/blogs/big-data/reduce-amazon-emr-and-amazon-mwaa-debugging-time-with-custom-agent-skills/
- **Published:** 2026-12-07

Learn how to build custom AWS DevOps Agent skills for Amazon EMR and Amazon MWAA. Encode
your team's failure patterns as SKILL.md decision trees, deploy them to your Agent
Space, and validate them with induced failures. At ZS Associates, a custom Amazon MWAA
skill cut root cause analysis time from about 2 hours to about 1.5 hours per incident.

### 179. How Commonwealth Bank of Australia built agentic data lineage

- **Publisher:** AWS (`aws-ml-blog`)
- **URL:** https://aws.amazon.com/blogs/machine-learning/how-commonwealth-bank-of-australia-built-agentic-data-lineage/
- **Published:** 2026-12-07

Commonwealth Bank of Australia and the AWS Generative AI Innovation Center built
CommDataIQ, an agentic data lineage application on Amazon Bedrock AgentCore and Amazon
Neptune Analytics. It answers natural-language questions about the bank's data estate
and simulates downstream impact in seconds, cutting impact analysis time by more than
50%.

### 180. Verifying mobile app integrity at the API layer using AWS serverless

- **Publisher:** AWS (`aws-compute-blog`)
- **URL:** https://aws.amazon.com/blogs/compute/verifying-mobile-app-integrity-at-the-api-layer-using-aws-serverless/
- **Published:** 2026-12-07

Valid user credentials can be reverse-engineered out of a mobile app and used from
unofficial clients your backend cannot distinguish. This post presents a layered
serverless architecture on AWS that verifies both the user and the application on every
API request, using platform attestation, a Lambda authorizer on Amazon API Gateway, and
the AWS WAF Mobile SDK.

### 181. How Piramal Finance built dynamic authorization of external APIs on AWS

- **Publisher:** AWS (`aws-industries-blog`)
- **URL:** https://aws.amazon.com/blogs/industries/how-piramal-finance-built-dynamic-authorization-of-external-apis-on-aws/
- **Published:** 2026-12-07

When its third-party authorization gateway was discontinued, Piramal Finance built an
in-house serverless authorization service on AWS rather than relicensing a commercial
product. Average API response time dropped from 215 ms to 133 ms, throughput reached
1,200 requests per second, and authorization costs fell 65-75%.

### 182. Scale your game playtesting and protect your IP with Amazon GameLift Streams and Amazon Bedrock

- **Publisher:** AWS (`aws-gametech-blog`)
- **URL:** https://aws.amazon.com/blogs/gametech/scale-your-game-playtesting-and-protect-your-ip-with-amazon-gamelift-streams-and-amazon-bedrock/
- **Published:** 2026-12-07

The Guidance for Scalable Game Playtesting and QA on AWS lets game studios upload
builds, stream them to testers in the browser, protect prerelease IP, and analyze player
feedback at scale with generative AI. This post helps studio leaders decide whether the
guidance fits their playtesting needs.

### 183. Build cross-Region disaster recovery for private Amazon MQ for RabbitMQ

- **Publisher:** AWS (`aws-big-data-blog`)
- **URL:** https://aws.amazon.com/blogs/big-data/build-cross-region-disaster-recovery-for-private-amazon-mq-for-rabbitmq/
- **Published:** 2026-12-07

Set up cross-Region disaster recovery for private Amazon MQ for RabbitMQ brokers without
public endpoints. This post walks through an active-passive architecture that uses
Amazon MQ Private Networking, VPC Lattice, and AWS RAM with RabbitMQ federation and a
message TTL policy to replicate messages across Regions over a private connection.

### 184. Compare data sharing consumer configurations with Amazon Redshift Test Drive

- **Publisher:** AWS (`aws-big-data-blog`)
- **URL:** https://aws.amazon.com/blogs/big-data/compare-data-sharing-consumer-configurations-with-amazon-redshift-test-drive/
- **Published:** 2026-12-07

With Amazon Redshift data sharing, you can isolate a workload onto its own consumer
warehouse, but sizing that consumer is guesswork. The new datashare mode in
NodeConfigCompare, part of Amazon Redshift Test Drive, replays your real workload
against multiple provisioned and serverless configurations and reports side-by-side
benchmarks, with no production impact.

### 185. Amazon’s central data team lowers Redshift costs, improves SLAs with RG

- **Publisher:** AWS (`aws-big-data-blog`)
- **URL:** https://aws.amazon.com/blogs/big-data/amazons-central-data-team-lowers-redshift-costs-improves-slas-with-rg/
- **Published:** 2026-12-07

The Amazon BDT-Content team moved 14 production Amazon Redshift clusters from RA3 to the
new Graviton-based RG nodes. With 30% fewer nodes, most jobs ran about 33% faster, and
the team cut Amazon Redshift costs by 30%, with no query or endpoint changes. Here are
their results and the lessons for planning your own RA3-to-RG upgrade.

### 186. AI governance for media content pipelines with AWS Unified Operations

- **Publisher:** AWS (`aws-media-blog`)
- **URL:** https://aws.amazon.com/blogs/media/ai-governance-for-media-content-pipelines-with-aws-unified-operations/
- **Published:** 2026-12-07

Media organizations are deploying generative AI across audio, video, and text pipelines
faster than governance can follow. This post shows how AWS Unified Operations and AWS
native tooling such as Amazon Bedrock Guardrails help media companies govern AI in
content pipelines and meet EU AI Act Article 50 and TAKE IT DOWN Act obligations.

### 187. Record demand, real deployment: Inside the 2026-2027 AWS Imagine Grant cohort

- **Publisher:** AWS (`aws-public-sector-blog`)
- **URL:** https://aws.amazon.com/blogs/publicsector/record-demand-real-deployment-inside-the-2026-2027-aws-imagine-grant-cohort/
- **Published:** 2026-12-07

Today we are announcing the 2026-2027 AWS Imagine Grant cohort: 28 nonprofits and $25
million invested in the sector since 2018. For the first time, AI was the most common
type of project, as these organizations move from early capability to production-grade
systems built on AWS.

### 188. From zero to game dev hero using Kiro

- **Publisher:** AWS (`aws-gametech-blog`)
- **URL:** https://aws.amazon.com/blogs/gametech/from-zero-to-game-dev-hero-using-kiro/
- **Published:** 2026-12-07

After four years building a Sega 32X game in C and SH-2 assembly, I hit a wall: my sound
engine had resisted months of rewrites. Then I tried Kiro. See how I used its spec-
driven approach to rebuild the sound engine, compress a 4 MB ROM, and build a WPF
content editor for my game Mudd: New Beginnings.

### 189. How HCLS security teams communicate risk to secure sustained investment

- **Publisher:** AWS (`aws-public-sector-blog`)
- **URL:** https://aws.amazon.com/blogs/publicsector/how-hcls-security-teams-communicate-risk-to-secure-sustained-investment/
- **Published:** 2026-12-07

Security leaders in healthcare and life sciences often lose funding not because the risk
disappeared, but because it was never translated into a business outcome the board could
act on. Learn to communicate risk in business terms and build a reporting layer from
your own AWS security posture data that pre-drafts that translation.

### 190. Introducing Amazon EC2 at the edge: High-performance networking for packet-intensive workloads (Gated Preview)

- **Publisher:** AWS (`aws-networking-blog`)
- **URL:** https://aws.amazon.com/blogs/networking-and-content-delivery/introducing-amazon-ec2-at-the-edge-high-performance-networking-for-packet-intensive-workloads-gated-preview/
- **Published:** 2026-12-07

Amazon EC2 at the Edge is now in gated preview. Run EC2 instances in AWS edge locations,
one hop from the internet's transit providers, and build packet-intensive workloads on
purpose-built M8iden-edge instances with up to 100 million packets per second and 100
Gbps of throughput per instance.

### 191. How UMass Amherst built campusGenAI on AWS for higher education

- **Publisher:** AWS (`aws-public-sector-blog`)
- **URL:** https://aws.amazon.com/blogs/publicsector/how-umass-amherst-built-campusgenai-on-aws-for-higher-education/
- **Published:** 2026-12-07

The University of Massachusetts Amherst built campusGenAI, a multi-model generative AI
platform on AWS, to give more than 9,000 students, faculty, and staff secure, equitable
access to leading AI models. Learn how the dataCore team used Amazon Bedrock, AWS
Fargate, and Amazon DocumentDB with institutional branding, SSO, and administrative
controls.

### 192. Keeping AWS Outposts and your stateful firewall on the same page

- **Publisher:** AWS (`aws-compute-blog`)
- **URL:** https://aws.amazon.com/blogs/compute/keeping-aws-outposts-and-your-stateful-firewall-on-the-same-page/
- **Published:** 2026-12-07

An AWS Outposts deployment behind a single stateful firewall with dual local gateway
uplinks can see long-lived sessions break when both uplinks are active, because return
traffic becomes asymmetric. This post explains why and shows three supported ways to
keep both uplinks active while preserving full stateful inspection.

### 193. Stateful node recovery using Amazon EC2 ENI force detach

- **Publisher:** AWS (`aws-compute-blog`)
- **URL:** https://aws.amazon.com/blogs/compute/stateful-node-recovery-using-amazon-ec2-eni-force-detach/
- **Published:** 2026-12-07

Release the secondary ENI from a failed Amazon EC2 instance using force detach with Auto
Scaling lifecycle hooks.

### 194. Phoenix AWS Quick User Group gets hands-on with agentic AI

- **Publisher:** AWS (`aws-ml-blog`)
- **URL:** https://aws.amazon.com/blogs/machine-learning/phoenix-aws-quick-user-group-gets-hands-on-with-agentic-ai/
- **Published:** 2026-12-07

The Phoenix Area AWS Quick User Group met at the Amazon PHX12 office in Tempe, Arizona
for a live, hands-on workshop. Attendees built agents, schedules, and workflows in AWS
Quick, worked through the latest releases, and shared their own use cases. This post
recaps the day and shows how to find or start a user group in your city.

### 195. Bring dashboards, datasets, and agents into one AWS Quick conversation

- **Publisher:** AWS (`aws-ml-blog`)
- **URL:** https://aws.amazon.com/blogs/machine-learning/bring-dashboards-datasets-and-agents-into-one-aws-quick-conversation/
- **Published:** 2026-12-07

Most organizations keep their numbers in vetted dashboards and governed datasets, yet
users still have to know which one holds the answer. This post shows an architecture
that brings dashboards, datasets, and agents into one AWS Quick conversation, using MCP
and Amazon Bedrock AgentCore so the right source answers each question without the user
naming it.

### 196. Access control with Trusted Language Extensions for PostgreSQL

- **Publisher:** AWS (`aws-database-blog`)
- **URL:** https://aws.amazon.com/blogs/database/access-control-with-trusted-language-extensions-for-postgresql/
- **Published:** 2026-12-07

On Amazon RDS for PostgreSQL and Amazon Aurora PostgreSQL, you can't edit pg_hba.conf to
decide which users connect from which networks. This post shows how to enforce the same
per-user, per-network rules with the clientauth hook in Trusted Language Extensions for
PostgreSQL (pg_tle), with denylist and allowlist examples.

### 197. How Amazon DocumentDB 8.x delivers superior price-performance

- **Publisher:** AWS (`aws-database-blog`)
- **URL:** https://aws.amazon.com/blogs/database/how-amazon-documentdb-8-x-delivers-superior-price-performance/
- **Published:** 2026-12-07

Amazon DocumentDB 8.x delivers superior price-performance compared to other managed
document databases, with its New Query Planner, dictionary-based compression, and
Graviton4-based R8g instances. Learn how these improvements, plus up to 43% lower total
cost of ownership with a database savings plan, can reduce your document database costs.

### 198. Parallel query in Amazon Aurora PostgreSQL and Amazon RDS for PostgreSQL, Part 2: Challenges, monitoring, and best practices

- **Publisher:** AWS (`aws-database-blog`)
- **URL:** https://aws.amazon.com/blogs/database/parallel-query-in-amazon-aurora-postgresql-and-amazon-rds-for-postgresql-part-2-challenges-monitoring-and-best-practices/
- **Published:** 2026-12-07

Parallel query in Amazon Aurora and Amazon RDS for PostgreSQL is automatic, which can
cause CPU saturation and unpredictable performance in production. In Part 2, we cover
the challenges, when to enable or disable parallel query, how to monitor it with Amazon
CloudWatch Database Insights and PostgreSQL 18 metrics, and best practices for
production.

### 199. Understanding parallel query in Amazon Aurora PostgreSQL and Amazon RDS for PostgreSQL: Part 1

- **Publisher:** AWS (`aws-database-blog`)
- **URL:** https://aws.amazon.com/blogs/database/understanding-parallel-query-in-amazon-aurora-postgresql-and-amazon-rds-for-postgresql-part-1/
- **Published:** 2026-12-07

PostgreSQL parallel query can speed up analytical workloads, but without careful
monitoring it can cause unexpected resource use in production. In Part 1, we introduce
how parallel query works in Amazon Aurora and Amazon RDS for PostgreSQL, walk through
every major parallel operation with real execution plans, and cover the parameters that
control it.

### 200. How Bajaj General Insurance achieved sub-second log search with Amazon OpenSearch Service

- **Publisher:** AWS (`aws-architecture-blog`)
- **URL:** https://aws.amazon.com/blogs/architecture/how-bajaj-general-insurance-achieved-sub-second-log-search-with-amazon-opensearch-service/
- **Published:** 2026-12-07

Bajaj General Insurance modernized its centralized observability platform with Amazon
OpenSearch Service, moving off a 15 TB PostgreSQL backend. Learn how tiered storage,
Amazon ElastiCache for Redis, and OpenSearch Dashboards cut log search from tens of
seconds to milliseconds and gave every engineering team self-service access.

### 201. How Meltwater boosted Elasticsearch performance with AWS Graviton4

- **Publisher:** AWS (`aws-architecture-blog`)
- **URL:** https://aws.amazon.com/blogs/architecture/how-meltwater-boosted-elasticsearch-performance-with-aws-graviton4/
- **Published:** 2026-12-07

Meltwater migrated the warm tier of its 300+ node Elasticsearch cluster from Intel I3en
to AWS Graviton4-based Amazon EC2 I8ge instances, achieving more than 2x performance
with fewer nodes, lower cost, and zero code changes. Learn the migration approach,
results, and lessons for large-scale JVM workloads.

### 202. The Istanbul Bridge Pattern: AWS Local Zones as a PII firewall for generative AI

- **Publisher:** AWS (`aws-architecture-blog`)
- **URL:** https://aws.amazon.com/blogs/architecture/the-istanbul-bridge-pattern-aws-local-zones-as-a-pii-firewall-for-generative-ai/
- **Published:** 2026-12-07

Regulated industries in Türkiye must keep PII in-country, yet frontier AI models run
only in nearby Regions. The Istanbul Bridge Pattern uses an AWS Local Zone as a PII
firewall: it detects, tokenizes, and stores PII locally, sending only sanitized payloads
to Amazon Bedrock in Frankfurt over AWS PrivateLink.

### 203. Building resilient workloads with Amazon EBS multi-AZ volumes

- **Publisher:** AWS (`aws-storage-blog`)
- **URL:** https://aws.amazon.com/blogs/storage/building-resilient-workloads-with-amazon-ebs-multi-az-volumes/
- **Published:** 2026-12-07

Amazon EBS multi-AZ volumes synchronously replicate every write to a standby
Availability Zone, with a recovery point objective of zero and failover in under 10
seconds. This post shows how they work, how to set them up on the console, and how to
detect problems and fail over.

### 204. Introducing the new Amazon Bedrock console

- **Publisher:** AWS (`aws-whats-new`)
- **URL:** https://aws.amazon.com/about-aws/whats-new/2026/12/amazon-bedrock-new-console-runtime/
- **Published:** 2026-12-07

Today, Amazon Bedrock introduces a new console that helps you build, govern, and scale
generative AI applications across your organization. Redesigned for the bedrock-runtime
endpoint, the new console brings model discovery, testing, API access, and monitoring
into one streamlined workflow, so you can find the right model and move quickly from
evaluation to production. Start in the model catalog to discover the latest frontier and
open-weight models from leading providers, then compare them in Workbench before writing
code. When you're ready to build, connect your application through the Anthropic- and
OpenAI-compatible APIs you already use, or through Amazon Bedrock's Converse and
InvokeModel APIs. As your applications grow, monitor usage across your account from the
dashboard and turn on model invocation logging to record requests for more details. The
new console is now available in all commercial AWS Regions. To get started, open the
Amazon Bedrock console .

### 205. Web Search on Amazon Bedrock now available for OpenAI GPT models on the bedrock-runtime endpoint

- **Publisher:** AWS (`aws-whats-new`)
- **URL:** https://aws.amazon.com/about-aws/whats-new/2026/12/bedrock-web-search-runtime/
- **Published:** 2026-12-07

Today, Web Search on Amazon Bedrock is available on the bedrock-runtime endpoint for all
OpenAI GPT frontier models supported on Bedrock. Web Search on Amazon Bedrock already
works with the bedrock-mantle endpoint. You can now add web grounding to applications
you run on bedrock-runtime, without switching endpoints, and use it with cross-Region
inference to route requests across AWS Regions for higher throughput. Web Search is a
built-in, server-side tool that performs web search entirely within AWS, maintaining
data residency within your secured AWS environment with zero data egress. It includes
domain filtering and user location, and supports English, Spanish, French, German,
Italian, and Japanese. Web Search combines an Amazon-operated web index of tens of
billions of continually refreshed documents with a knowledge graph of verified facts. It
returns semantic snippets instead of raw pages, so results fit efficiently in the
model's context window with low latency. With one tool added to your OpenAI Responses
API request, Bedrock handles the search server-side and returns a grounded response with
citations. Web Search on bedrock-runtime is generally available today&nbsp; through US
and Global cross-Region inference profiles. Authorization, tool invocation, and AWS
CloudTrail logging stay in your source Region. Model inference runs in a Region that
your selected inference profile allows. To get started, see the Amazon Bedrock User
Guide . For cost details, visit the Amazon Bedrock pricing page .

### 206. Retire your Kafka consumer loop with Amazon MSK and AWS Lambda

- **Publisher:** AWS (`aws-architecture-blog`)
- **URL:** https://aws.amazon.com/blogs/architecture/retire-your-kafka-consumer-loop-with-amazon-msk-and-aws-lambda/
- **Published:** 2026-12-07

Migrating a hand-built Kafka consumer loop to Amazon MSK and AWS Lambda moves polling,
work claiming, retries, and dead-lettering from code you operate into configuration you
set. This post shows which pieces become managed and which stay yours, plus three event
source mapping behaviors that are easy to get wrong.

### 207. Durability for Amazon ElastiCache for Valkey is now available in the AWS European Sovereign Cloud

- **Publisher:** AWS (`aws-whats-new`)
- **URL:** https://aws.amazon.com/about-aws/whats-new/2026/12/elasticache-durability-european-sovereign-cloud/
- **Published:** 2026-12-07

Durability for Amazon ElastiCache for Valkey is&nbsp;now available in the AWS European
Sovereign Cloud (Germany) Region. With durability, you can use ElastiCache for workloads
that need microsecond read latency and can't tolerate data loss, while meeting the data
residency, operational autonomy, and resiliency needs of the AWS European Sovereign
Cloud. ElastiCache durability stores your data in a Multi-AZ transactional log, which
supports fast failover, recovery, and node restarts. You can choose from two write
options. Synchronous writes persist data across at least two Availability Zones before
responding to the client, providing zero data loss with single-digit millisecond write
latency. Asynchronous writes persist data after responding to the client, keeping
microsecond write latency at no additional cost. With asynchronous writes, up to 10
seconds of uncommitted data could be lost in a rare failure. Both options keep
microsecond read latency. Customers can use durability for workloads such as long-term
memory for AI agents, agent workflow state, retrieval-augmented generation (RAG)
knowledge bases, payment tokenization, and real-time inventory management. Durability is
supported for Valkey 9.0 and newer. You can enable it when you create a new cluster
through the AWS Management Console, AWS SDK, or AWS CLI. To learn more, see the &nbsp;
ElastiCache durability documentation&nbsp; and &nbsp; Amazon ElastiCache pricing&nbsp; .

### 208. Import AI 484: Semi-autonomous AI research; Google's cell LLM; and a love letter for an AI

- **Publisher:** Import AI (Substack) (`import-ai`)
- **URL:** https://importai.substack.com/p/import-ai-484-semi-autonomous-ai
- **Published:** 2026-12-07

Who decides about the moon?

### 209. The unreasonable effectiveness of ticketing systems for agents

- **Publisher:** LangChain (`langchain-blog`)
- **URL:** https://www.langchain.com/blog/unreasonable-effectiveness-of-ticketing-systems-for-agents
- **Published:** 2026-12-07

Harrison Chase on why ticketing systems work so well for agents, depending on whether
humans or agents create the tickets and who does them.

### 210. Amazon Connect Customer now supports multilingual conversational analytics

- **Publisher:** AWS (`aws-whats-new`)
- **URL:** https://aws.amazon.com/about-aws/whats-new/2026/12/connect-customer-multilingual-analytics/
- **Published:** 2026-12-07

Amazon Connect Customer now supports analytics for conversations in up to five different
languages. The spoken language is automatically detected for each conversation turn,
creating transcripts that follow language switches. Language-specific analytics, such as
sentiment analysis and redaction, are applied per language where available, and the
summary is generated in the most spoken language. The set of languages is configured in
a single flow block, eliminating the need for conditional logic or multiple flow blocks.
For example, a flow can start by enabling conversational analytics, then provide
customers with a greeting and a choice of language. Conversational analytics seamlessly
transitions across the language choice and continues tracking language switches
throughout the interaction. To learn more about conversational analytics, see the
Connect Customer Administrator Guide . For a list of conversational analytics features
by AWS Region, refer to Availability of Connect Customer features by Region . To learn
more about Amazon Connect Customer, an agentic AI solution that helps enterprises
deliver exceptional customer experiences, visit the Amazon Connect Customer website .

### 211. AWS Free Tier adds new ways to earn credits with AWS Amplify and Amazon DynamoDB

- **Publisher:** AWS (`aws-whats-new`)
- **URL:** https://aws.amazon.com/about-aws/whats-new/2026/12/free-tier-credits-amplify-dynamodb/
- **Published:** 2026-12-07

New AWS customers can now earn AWS Free Tier credits with two new activities: deploying
a full-stack web app with AWS Amplify and creating a table with Amazon DynamoDB. Each
activity guides you step by step from the AWS Console Home so you can get hands-on with
AWS services. With seven activities available, choose any five and earn USD $20 for
each, up to USD $100 in additional credits, on top of the USD $100 you receive when you
sign up.. In the Amplify activity, you launch a React, Next.js, Astro, or Nuxt app with
a managed database and user sign-in. You can deploy from Git, from a zip file, or with
an AI agent, and Amplify builds and hosts the app with no servers to manage. In the
DynamoDB activity, you create a table and learn the essential settings for a serverless,
fully managed NoSQL database. The activities are available to new customers on the Free
account plan and the Paid account plan. You can find them in the Explore AWS widget on
the AWS Console Home dashboard. To learn more, see Earning additional credits in the AWS
Billing User Guide, or visit AWS Free Tier .

### 212. Amazon Connect Customer provides real-time conversational analytics for end-customer self-service experiences

- **Publisher:** AWS (`aws-whats-new`)
- **URL:** https://aws.amazon.com/about-aws/whats-new/2026/12/connect-real-time-analytics-self-service/
- **Published:** 2026-12-07

Amazon Connect Customer now provides real-time conversational analytics for end-customer
self-service experiences. Analytics include customer sentiment throughout the call which
helps identify opportunities to improve AI-driven experiences based on actual
conversations. Additionally, when automated interactions require human assistance,
agents first receive a summary of the AI interaction, helping them understand context
immediately and quickly address customer needs. To learn more about conversational
analytics, see the Connect Customer Administrator Guide . For a list of conversational
analytics features by AWS Region, refer to Availability of Connect Customer features by
Region . To learn more about Amazon Connect Customer, an agentic AI solution that helps
enterprises deliver exceptional customer experiences, visit the Amazon Connect Customer
website.

### 213. AWS IoT Core now supports custom domain names for the AWS IoT credential provider

- **Publisher:** AWS (`aws-whats-new`)
- **URL:** https://aws.amazon.com/about-aws/whats-new/2026/12/aws-iot-custom-domain-credentials/
- **Published:** 2026-12-07

AWS IoT Core now enables you to use configurable endpoints , including custom domain
names, when your devices request temporary credentials from the AWS IoT credential
provider to securely call other AWS services. Your devices can now use domains you own
for both messaging and credentials, and hence AWS endpoint names need not be hard coded
into device firmware. This makes it easier to manage, migrate, and scale your device
fleet. The AWS IoT credential provider lets devices exchange their X.509 certificates
for temporary credentials from AWS Security Token Service (AWS STS). Devices then use
these credentials to call AWS services such as Amazon Kinesis Video Streams &nbsp;and
Amazon Simple Storage Service . With the new launch, devices can use your own custom
domain names to get credentials, the same way they already do for IoT messaging. This
keeps your branding consistent and reduces the number of endpoints you configure on each
device. Configurable endpoint support for AWS IoT credential provider endpoint is
available in all AWS Regions where AWS IoT Core is available. AWS IoT credential
provider endpoints are supported at no additional charge. For more information, refer to
the AWS IoT Core developer guide .

### 214. Amazon EC2 High Memory U7i instances now available in AWS Asia Pacific (New Zealand) region

- **Publisher:** AWS (`aws-whats-new`)
- **URL:** https://aws.amazon.com/about-aws/whats-new/2026/12/ec2-u7i-instances-new-zealand/
- **Published:** 2026-12-07

Amazon EC2 High Memory U7in-16TB instances (u7in-16tb.224xlarge) are now available in
the AWS Asia Pacific (New Zealand) region. U7i instances are part of the AWS 7th
generation and are powered by custom fourth generation Intel Xeon Scalable processors
(Sapphire Rapids). U7in-16TB instances offer 16 TiB of DDR5 memory, enabling customers
to scale transaction processing throughput in a fast growing data environment. U7in-16TB
instances provide 896 vCPUs, up to 100 Gbps of Amazon EBS bandwidth for faster data
loading and backups, and 200 Gbps of network bandwidth with support for ENA Express. U7i
instances are well suited for customers running mission critical in-memory databases
such as SAP HANA, Oracle, and SQL Server. To learn more about U7i instances, visit the
Amazon EC2 U7i instances page .

### 215. Claude Sonnet 5.5 on Amazon Bedrock cross-Region inference is now available in Japan

- **Publisher:** AWS (`aws-whats-new`)
- **URL:** https://aws.amazon.com/about-aws/whats-new/2026/12/claude-sonnet-5-5-japan-cris/
- **Published:** 2026-12-07

Anthropic's Claude Sonnet 5.5 is now available on Amazon Bedrock with Japan cross-Region
inference. Customers in Asia Pacific (Tokyo) and Asia Pacific (Osaka) can now use Claude
Sonnet 5.5 while keeping inference processing within Japan. With the Japan geographic
inference profile, Amazon Bedrock routes requests between the Tokyo and Osaka Regions to
help maintain throughput and availability during peak demand, while customer data stays
within Japan. This helps organizations with data residency requirements, including those
in financial services, healthcare, and the public sector, adopt Claude Sonnet 5.5 for
coding, agentic workflows, and knowledge work. Claude Sonnet 5.5 is also available with
Global cross-Region inference for workloads that need the highest throughput without
geographic constraints. To get started, use the inference profile ID
jp.anthropic.claude-sonnet-5-5 from Asia Pacific (Tokyo) or Asia Pacific (Osaka). To
learn more, see the Claude Sonnet 5.5 model card and regional availability .

### 216. Harness Adapters for All, Now!

- **Publisher:** Hugging Face (`huggingface-blog`)
- **URL:** https://huggingface.co/blog/harness-adapters-for-all
- **Published:** 2026-12-07

(no summary in feed)

### 217. Joint statement from OpenAI and Anthropic on recent advances in cryptography

- **Publisher:** OpenAI (`openai-blog`)
- **URL:** https://openai.com/index/joint-statement-recent-advances-cryptography
- **Published:** 2026-12-05

OpenAI and Anthropic report weaknesses in some cryptography used online and support
faster adoption of NIST’s post-quantum standards, which are unaffected.

### 218. AWS Interconnect - last mile is now generally available with Megaport

- **Publisher:** AWS (`aws-whats-new`)
- **URL:** https://aws.amazon.com/about-aws/whats-new/2026/12/interconnect-last-mile-ga-megaport/
- **Published:** 2026-12-04

Today, AWS announced the general availability of AWS Interconnect - last mile with
Megaport. You can now connect your data center, branch office, or colocation facility to
AWS through Megaport's network of more than 1,200 enabled data centers across 31
countries. AWS Interconnect - last mile gives you managed, private, resilient
connections to AWS, so you don't have to order cross-connects or configure routers.
Every connection is provisioned by default across two physically diverse locations with
four redundant links. It is backed by a 99.99% availability SLA up to the Direct Connect
port, with zero downtime maintenance. Traffic between AWS and partner edge devices is
encrypted with MACsec by default. You can scale bandwidth from 1 Gbps to 100 Gbps on
demand in the AWS Management Console. In October, Megaport launched support for AWS
Interconnect - last mile in preview and adopted the open specification that powers the
service. With today's GA launch, you get the same consistent, simple experience across
Lumen, AT&amp;T, and Megaport, with Equinix available in preview. Interconnect - last
mile connections with Megaport are available through the San Jose and Northern Virginia
metros. You can create connections from the AWS Management Console or the Megaport
portal, or using AWS CLI , or AWS Interconnect API . For pricing, see AWS Interconnect -
last mile pricing . To learn more, see the AWS Interconnect - last mile documentation .

### 219. Introducing AWS Credential Daemon

- **Publisher:** AWS (`aws-security-blog`)
- **URL:** https://aws.amazon.com/blogs/security/introducing-aws-credential-daemon/
- **Published:** 2026-12-04

Developer workstations have quietly become one of the hardest and most overlooked places
in the enterprise to secure. Unlike tightly secured production environments, a
developer’s laptop is built for speed and broad reach. To get work done, developers and
their coding agents hold standing access across code repositories, build pipelines, and
cloud accounts. Today, we’re […]

### 220. GLM 5.4 by Z.ai is now generally available on Amazon Bedrock

- **Publisher:** AWS (`aws-whats-new`)
- **URL:** https://aws.amazon.com/about-aws/whats-new/2026/12/amazon-bedrock-glm-5-4/
- **Published:** 2026-12-04

Amazon Bedrock now supports GLM 5.4 from Z.ai, a model that extends coding beyond
traditional software development to tasks such as building games, creating videos, and
designing 3D and mechanical models. Customers using GLM 5.4 on Amazon Bedrock get Z.ai's
latest flagship model with the security and compliance posture of AWS. GLM 5.4 is Z.ai's
first model built on a Loop Transformer architecture. It runs 28 layers of the GLM-5
base model across two iterations, so it reasons more deeply at a 750B-parameter scale
without adding parameters. Z.ai reports intelligence comparable to models with 2T to 3T
parameters. GLM 5.4 combines a 1-million-token context window with up to 128K output
tokens, and its Low, High, and Highest reasoning settings let you balance latency and
token consumption against task difficulty. GLM 5.4 is available to eligible enterprise
customers and is accessible through the US and Global cross-Region inference profiles.
To get started, you can access the model in the Amazon Bedrock console or
programmatically through supported Amazon Bedrock APIs. For information about supported
AWS Regions, endpoints, APIs, features, inference profiles, and pricing, see the Amazon
Bedrock documentation . To learn more, visit the Amazon Bedrock product page .

### 221. Scaling Data Processing for Agentic Workloads with NVIDIA Reference Architecture

- **Publisher:** NVIDIA (`nvidia-developer-blog`)
- **URL:** https://developer.nvidia.com/blog/scaling-data-processing-for-agentic-workloads-with-nvidia-reference-architecture/
- **Published:** 2026-12-04

To do useful work, AI agents need access to company knowledge and the tools to act on
it. Proprietary data distributed across enterprise applications,...

### 222. AWS IAM now gives each AI agent and workload its own identity (preview)

- **Publisher:** AWS (`aws-security-blog`)
- **URL:** https://aws.amazon.com/blogs/security/aws-iam-now-gives-each-ai-agent-and-workload-its-own-identity-preview/
- **Published:** 2026-12-04

This week we introduced a capability to provide each workload, including each AI agent,
a unique identity in AWS Identity and Access Management (IAM) with IAM agent and
workload identity. You manage these identities centrally across your organization, and
AWS Security Token Service (AWS STS) checks facts about each workload before it issues
short-lived credentials. […]

### 223. How NVIDIA NIM Tuning Delivers 2x Throughput for Open Models

- **Publisher:** NVIDIA (`nvidia-developer-blog`)
- **URL:** https://developer.nvidia.com/blog/how-nvidia-nim-tuning-delivers-2x-throughput-for-open-models/
- **Published:** 2026-12-04

When a new open model is released, inference teams need to get it into production
quickly and efficiently. That means selecting a compatible checkpoint,...

### 224. Commitment tuning: Training reasoning models without annotated rationales

- **Publisher:** Google Research (`google-research-blog`)
- **URL:** https://research.google/blog/commitment-tuning-training-reasoning-models-without-annotated-rationales/
- **Published:** 2026-12-04

General Science

### 225. Expanding AI access for California’s public servants

- **Publisher:** OpenAI (`openai-blog`)
- **URL:** https://openai.com/index/expanding-ai-access-california-government
- **Published:** 2026-12-04

Eligible California state and local agencies can get ChatGPT Enterprise with no monthly
platform fee per user and 50% off usage. Learn how to request a quote.

### 226. Measure GPU Compute Efficiency at Scale with NVIDIA Tensor Flop Utilization

- **Publisher:** NVIDIA (`nvidia-developer-blog`)
- **URL:** https://developer.nvidia.com/blog/measure-gpu-compute-efficiency-at-scale-with-nvidia-tensor-flop-utilization/
- **Published:** 2026-12-04

In LLM training, Model FLOPs Utilization (MFU) and Hardware FLOPs Utilization (HFU) are
key measures of ML training efficiency. But how do we measure them at...

### 227. Ash: a leading Physical AI model built for the edge

- **Publisher:** Hugging Face (`huggingface-blog`)
- **URL:** https://huggingface.co/blog/MultiverseComputingCAI/ash-a-compact-robot-model
- **Published:** 2026-12-04

(no summary in feed)

### 228. Declare AI agent workloads once and run them from your laptop to Kubernetes with AX

- **Publisher:** Google Developers (`google-developers-blog`)
- **URL:** https://developers.googleblog.com/run-ai-agents-on-kubernetes-with-ax/
- **Published:** unknown-date

An AI agent that runs on your laptop usually needs a second setup on a Kubernetes
cluster, because the sandbox, files, network rules, keys, and machine sizes change. This
post declares a coding agent as three AX manifests (a Workspace, a Gateway, and a Task),
runs it on a local Kubernetes cluster, checks what its sandbox can see, and copies the
same manifests to GKE. It follows the previous post, "Agents are sessions, not
requests", and the reader can hand the example to their coding agent.

### 229. What's new in TensorFlow 2.22

- **Publisher:** Google Developers (`google-developers-blog`)
- **URL:** https://developers.googleblog.com/whats-new-in-tensorflow-222/
- **Published:** unknown-date

TensorFlow 2.22 has been released! Highlights include Python 3.14 support, NVIDIA
tensorflow-cuda13 ...

### 230. Announcing ADK for Kotlin 2.0: Graph-Based Workflows and Production-Ready Agents for the JVM

- **Publisher:** Google Developers (`google-developers-blog`)
- **URL:** https://developers.googleblog.com/announcing-adk-for-kotlin-20-graph-based-workflows-and-production-ready-agents-for-the-jvm/
- **Published:** unknown-date

Agent Development Kit (ADK) for Kotlin 2.0 brings graph-based workflow orchestration to
the JVM with an idiomatic Kotlin DSL, typed function nodes, ClassifierNode routing,
declarative retries, and human-in-the-loop checkpoints. Alongside workflow graphs, the
release includes bidirectional live streaming (Runner.runLive), first-party Claude,
OpenAI, and Spring AI adapters, EnvironmentToolset, OpenTelemetry tracing, and Dev UI
graph visualization.

### 231. On-device structured decisions in Google AI Edge Gallery

- **Publisher:** Google Developers (`google-developers-blog`)
- **URL:** https://developers.googleblog.com/on-device-structured-decisions-in-google-ai-edge-gallery/
- **Published:** unknown-date

Discover how to run single-pass, on-device structured decisions (Boolean, Choice, and
Score) in milliseconds using ML Kit and MediaPipe Tasks. Explore real-time AI Dino Run
and Photo Check interactive showcases in Google AI Edge Gallery to evaluate decisions
offline without per-token cloud costs. Build fast, calibrated local AI logic into your
Android, iOS, web, and desktop applications today.

### 232. Securing machine-to-machine access to Gemini Enterprise agents

- **Publisher:** Google Developers (`google-developers-blog`)
- **URL:** https://developers.googleblog.com/securing-machine-to-machine-access-to-gemini-enterprise-agents/
- **Published:** unknown-date

This post explains how to secure machine-to-machine access to Gemini Enterprise agents
using a two-layer Cloud IAM architecture to enforce least-privilege isolation. It
outlines three keyless authentication patterns—Direct Google Identity, Direct Workload
Identity Federation (WIF), and WIF with Service Account impersonation—allowing
developers to restrict programmatic callers without relying on static keys. Practical
code samples and verification scripts are available via the companion GitHub repository.

### 233. Bringing Health AI to the Edge with MedGemma 2

- **Publisher:** Google Developers (`google-developers-blog`)
- **URL:** https://developers.googleblog.com/bringing-health-ai-to-the-edge-with-medgemma-2/
- **Published:** unknown-date

MedGemma 2 E4B is now available for Google AI Edge, enabling developers to run
multimodal, tool-enabled health AI models 100% offline with mixed-precision INT4
quantization (~4–5 GB active RAM). Developers can quickly prototype using pre-converted
.litertlm checkpoints via LiteRT-LM or fine-tune and convert custom weights across
mobile, desktop, and web environments. Additionally, a new Biosafety Docs Demo showcases
on-device RAG using EmbeddingGemma 2 for verifiable, line-level document citations.

### 234. Optimizing Splash Attention with JAX and XLA on Ironwood (TPU v7x)

- **Publisher:** Google Developers (`google-developers-blog`)
- **URL:** https://developers.googleblog.com/optimizing-splash-attention-with-jax-and-xla-on-ironwood-tpu-v7x/
- **Published:** unknown-date

This post explores how to optimize Splash Attention on Ironwood (TPU v7x) using standard
JAX primitives and targeted XLA compiler co-design instead of custom low-level kernels.
By leveraging declarative layout constraints, user-guided fusions, and multi-buffering,
we achieved up to a 1.10x speedup over specialized kernels on benchmark MHA
configurations and a 1.15x geomean speedup across 20 attention workloads.

### 235. Longitudinal simulations for evaluating AI health agents

- **Publisher:** Google Developers (`google-developers-blog`)
- **URL:** https://developers.googleblog.com/evaluating-personal-ai-agents-with-longitudinal-simulation/
- **Published:** unknown-date

This post explores an evaluation framework for personal AI health agents that runs
unmodified production code across simulated weeks and months using virtual clocks and
stateful simulated users. Developers can leverage code-blind agentic judges guided by
product guidelines to audit multi-week agent behavior, catch complex regressions, and
link findings directly to saved timeline snapshots.

### 236. Bringing Google Antigravity to Your Eclipse IDE!

- **Publisher:** Google Developers (`google-developers-blog`)
- **URL:** https://developers.googleblog.com/bringing-google-antigravity-to-your-eclipse-ide/
- **Published:** unknown-date

Google Antigravity is now available on the Eclipse Marketplace, bringing autonomous
Gemini-powered AI agents directly into your enterprise Eclipse workspace. The extension
integrates with native Eclipse features like the Compare editor and terminal command
buffers to support Java, C/C++, and cloud backend workflows. Developers can leverage
intelligent agent orchestration and background sandboxes while maintaining strict
workspace trust controls and protecting uncommitted changes.

### 237. Catch token misuse with Agent Anomaly Detection

- **Publisher:** Google Developers (`google-developers-blog`)
- **URL:** https://developers.googleblog.com/catch-token-misuse-with-agent-anomaly-detection/
- **Published:** unknown-date

This post introduces the Token Misuse detector in Agent Anomaly Detection, designed to
identify runaway AI agent token waste without flagging legitimate power users. It
details three common abuse patterns—token spikes, recursive meta-summaries, and infinite
loops—and explains how a two-stage statistical and LLM-based analysis pipeline separates
intent from total token volume. Evaluation on simulated document-review traffic
demonstrated recall increasing from 29% to 76% and precision reaching 98% with zero
false positives on heavy, honest workflows.

### 238. How PayerMax lifted checkout conversion by 6.3% and Payment Success Rate by 3.8% with the dynamic Google Pay button

- **Publisher:** Google Developers (`google-developers-blog`)
- **URL:** https://developers.googleblog.com/how-payermax-lifted-checkout-conversion-by-63-and-payment-success-rate-by-38-with-the-dynamic-google-pay-button/
- **Published:** unknown-date

PayerMax achieved a 6.3% increase in checkout conversion and a 3.8% lift in Payment
Success Rate by integrating Google Pay's dynamic button API. The component automatically
handles saved card previews, localization, and Material 3 theming, eliminating the need
to manually maintain static image assets and translation files. Developers can implement
the feature seamlessly on Android using Jetpack Compose or on the Web via open-source
wrappers.

### 239. Benchmarking MoE Training on Ironwood, Part 2: Pursuing peak performance

- **Publisher:** Google Developers (`google-developers-blog`)
- **URL:** https://developers.googleblog.com/benchmarking-moe-training-on-ironwood-part-2-pursuing-peak-performance/
- **Published:** unknown-date

This blog post details how Google Cloud successfully benchmarked DeepSeek-V3 671B
pretraining across up to 8,192 Ironwood (TPU7x) chips. It explains the introduction of
batch-split scheduling to hide communication under compute and highlights optimizations
for high-bandwidth memory (HBM) capacity, HBM bandwidth, and TensorCore efficiency to
achieve peak performance.

### 240. Benchmarking MoE Training on Ironwood, Part 1: Scaling to 8K Chips

- **Publisher:** Google Developers (`google-developers-blog`)
- **URL:** https://developers.googleblog.com/benchmarking-moe-training-on-ironwood-part-1-scaling-to-8k-chips/
- **Published:** unknown-date

This blog post details how to benchmark and scale large Mixture-of-Experts (MoE) models
like DeepSeek-V3 up to 8,192 Ironwood chips using MaxText and JAX. It highlights
developer strategies such as combining heavy Fully Sharded Data Parallelism (FSDP) with
Expert Parallelism (EP), integrating FP8 quantization to slash communication overhead,
and applying custom kernel optimizations like GMM v2 and splash attention to maximize
training efficiency.

### 241. From Files to Cited Answers in One API Call: Managed Ingestion and SearchDocuments in Agent Retrieval

- **Publisher:** Google Developers (`google-developers-blog`)
- **URL:** https://developers.googleblog.com/from-files-to-cited-answers-in-one-api-call-managed-ingestion-and-searchdocuments-in-agent-retrieval/
- **Published:** unknown-date

Agent Retrieval in Vertex AI introduces managed ingestion and SearchDocuments to replace
custom chunking and embedding pipelines. Developers can now import document and video
files directly from Cloud Storage and query them with a single API call for cited page
numbers and timestamped results. The feature supports hybrid retrieval, metadata
filtering, reranking, and multimodal video audio search.

### 242. Did the user ask for this? Securing AI agents against intent hijacking with Semantic governance policies

- **Publisher:** Google Developers (`google-developers-blog`)
- **URL:** https://developers.googleblog.com/did-the-user-ask-for-this-securing-ai-agents-against-intent-hijacking-with-semantic-governance-policies/
- **Published:** unknown-date

Semantic governance policies protect AI agents from indirect prompt injection and intent
hijacking by validating every proposed tool call against user intent and natural
language constraints before execution. As demonstrated on the AgentDojo benchmark using
a Gemini 2.5 Flash agent, this mechanism reduced attack success rates from 48.7% to 0.9%
while maintaining high task utility. Developers can leverage these policies in preview
within the Gemini platform via Agent Gateway to secure tool-use workflows.

### 243. How to securely connect internal Cloud Run MCP servers to Gemini Enterprise

- **Publisher:** Google Developers (`google-developers-blog`)
- **URL:** https://developers.googleblog.com/how-to-securely-connect-internal-cloud-run-mcp-servers-to-gemini-enterprise/
- **Published:** unknown-date

How to connect Gemini Enterprise privately to internal StreamableHTTP MCP servers on
Cloud Run using Egress Agent Gateway, Private Service Connect, FQDN-scoped Private Cloud
DNS, and dual-header OAuth 2.0 authentication.

### 244. How to handle user, connector, and agent auth in Gemini Enterprise with a custom UI

- **Publisher:** Google Developers (`google-developers-blog`)
- **URL:** https://developers.googleblog.com/how-to-handle-user-connector-and-agent-auth-in-gemini-enterprise-with-a-custom-ui/
- **Published:** unknown-date

When building a custom enterprise UI on top of Gemini Enterprise's :streamAssist API,
developers must manually implement three core authentication layers. These include
authenticating users or workloads via Google Identity or Workforce/Workload Identity
Federation, managing third-party 3-legged OAuth (3LO) for Federated Connectors through
the Keystore, and configuring on-demand per-tool OAuth for custom ADK agents using
Vertex AI Agent Engine and GCP Auth Manager.

### 245. Agent Anomaly Detection: Safeguarding agents across other clouds

- **Publisher:** Google Developers (`google-developers-blog`)
- **URL:** https://developers.googleblog.com/agent-anomaly-detection-safeguarding-agents-across-other-clouds/
- **Published:** unknown-date

Agent Anomaly Detection now monitors ADK agents running across AWS, Azure, or on-
premises by analyzing their traces and logs in your Google Cloud project. By ingesting
OpenTelemetry-formatted data through the Telemetry API, it evaluates full conversations
for behavioral drift without needing access to the agent's underlying runtime. This
enables security teams to detect risks like rogue behaviors, tool misuse, and resource
exhaustion across multi-cloud environments.

### 246. Check what your AI agents do before they do it, with Semantic governance policies

- **Publisher:** Google Developers (`google-developers-blog`)
- **URL:** https://developers.googleblog.com/check-what-your-ai-agents-do-before-they-do-it-with-semantic-governance-policies/
- **Published:** unknown-date

Semantic governance policies enable developers to govern AI agents by evaluating every
proposed tool call inline before execution. Operating via Agent Gateway, the policy
engine checks each action against user intent and plain-language rules to prevent
unauthorized data sharing and prompt injection attacks. Developers can easily attach
natural-language constraints to their agents and monitor auditable verdicts through
Cloud Logging.

### 247. Multi-Turn Agentic Reinforcement Learning with Tunix and Gemma 4 on Google TPUs

- **Publisher:** Google Developers (`google-developers-blog`)
- **URL:** https://developers.googleblog.com/multi-turn-agentic-reinforcement-learning-with-tunix-and-gemma-4-on-google-tpus/
- **Published:** unknown-date

This post walks developers through training a multi-turn, tool-using LLM agent using
Tunix and Gemma 4 on Cloud TPUs. By leveraging agentic Group Relative Policy
Optimization (GRPO) and asynchronous vLLM rollouts, the approach significantly improves
complex reasoning and tool compliance in interactive environments.

### 248. Announcements

- **Publisher:** Anthropic (`anthropic-news`)
- **URL:** https://www.anthropic.com/news/announcements
- **Published:** unknown-date

(HTML index entry — open URL for full text; do not invent body content.)

### 249. Joint Statement Cryptography

- **Publisher:** Anthropic (`anthropic-news`)
- **URL:** https://www.anthropic.com/news/joint-statement-cryptography
- **Published:** unknown-date

(HTML index entry — open URL for full text; do not invent body content.)

### 250. Features

- **Publisher:** Anthropic (`anthropic-news`)
- **URL:** https://www.anthropic.com/news/features
- **Published:** unknown-date

(HTML index entry — open URL for full text; do not invent body content.)

### 251. Risk Report Updates

- **Publisher:** Anthropic (`anthropic-news`)
- **URL:** https://www.anthropic.com/news/risk-report-updates
- **Published:** unknown-date

(HTML index entry — open URL for full text; do not invent body content.)

### 252. Joint Statement Post Quantum Cryptography

- **Publisher:** Anthropic (`anthropic-news`)
- **URL:** https://www.anthropic.com/news/joint-statement-post-quantum-cryptography
- **Published:** unknown-date

(HTML index entry — open URL for full text; do not invent body content.)

### 253. Security

- **Publisher:** Anthropic (`anthropic-news`)
- **URL:** https://www.anthropic.com/news/security
- **Published:** unknown-date

(HTML index entry — open URL for full text; do not invent body content.)

### 254. Ipo Close

- **Publisher:** Anthropic (`anthropic-news`)
- **URL:** https://www.anthropic.com/news/ipo-close
- **Published:** unknown-date

(HTML index entry — open URL for full text; do not invent body content.)

### 255. Anthropic Prices Initial Public Offering

- **Publisher:** Anthropic (`anthropic-news`)
- **URL:** https://www.anthropic.com/news/anthropic-prices-initial-public-offering
- **Published:** unknown-date

(HTML index entry — open URL for full text; do not invent body content.)

### 256. Roadshow Launch

- **Publisher:** Anthropic (`anthropic-news`)
- **URL:** https://www.anthropic.com/news/roadshow-launch
- **Published:** unknown-date

(HTML index entry — open URL for full text; do not invent body content.)

### 257. Ai For Science Expands Foundations Research Institutions

- **Publisher:** Anthropic (`anthropic-news`)
- **URL:** https://www.anthropic.com/news/ai-for-science-expands-foundations-research-institutions
- **Published:** unknown-date

(HTML index entry — open URL for full text; do not invent body content.)

### 258. Expanding Partnership Gsa

- **Publisher:** Anthropic (`anthropic-news`)
- **URL:** https://www.anthropic.com/news/expanding-partnership-gsa
- **Published:** unknown-date

(HTML index entry — open URL for full text; do not invent body content.)

### 259. Partnerships

- **Publisher:** Anthropic (`anthropic-news`)
- **URL:** https://www.anthropic.com/news/partnerships
- **Published:** unknown-date

(HTML index entry — open URL for full text; do not invent body content.)

### 260. S1 Sec

- **Publisher:** Anthropic (`anthropic-news`)
- **URL:** https://www.anthropic.com/news/s1-sec
- **Published:** unknown-date

(HTML index entry — open URL for full text; do not invent body content.)

### 261. Donating Agent Skills To The Agentic Ai Foundation

- **Publisher:** Anthropic (`anthropic-news`)
- **URL:** https://www.anthropic.com/news/donating-agent-skills-to-the-agentic-ai-foundation
- **Published:** unknown-date

(HTML index entry — open URL for full text; do not invent body content.)

### 262. Product

- **Publisher:** Anthropic (`anthropic-news`)
- **URL:** https://www.anthropic.com/news/product
- **Published:** unknown-date

(HTML index entry — open URL for full text; do not invent body content.)

### 263. Open Call Guest Investigators Life Sciences

- **Publisher:** Anthropic (`anthropic-news`)
- **URL:** https://www.anthropic.com/news/open-call-guest-investigators-life-sciences
- **Published:** unknown-date

(HTML index entry — open URL for full text; do not invent body content.)

### 264. Christopher Stubbs Joins Long Term Benefit Trust

- **Publisher:** Anthropic (`anthropic-news`)
- **URL:** https://www.anthropic.com/news/christopher-stubbs-joins-long-term-benefit-trust
- **Published:** unknown-date

(HTML index entry — open URL for full text; do not invent body content.)

### 265. Public Benefit Fund

- **Publisher:** Anthropic (`anthropic-news`)
- **URL:** https://www.anthropic.com/news/public-benefit-fund
- **Published:** unknown-date

(HTML index entry — open URL for full text; do not invent body content.)

### 266. An Update On Independent Evaluators

- **Publisher:** Anthropic (`anthropic-news`)
- **URL:** https://www.anthropic.com/news/an-update-on-independent-evaluators
- **Published:** unknown-date

(HTML index entry — open URL for full text; do not invent body content.)

### 267. Policy

- **Publisher:** Anthropic (`anthropic-news`)
- **URL:** https://www.anthropic.com/news/policy
- **Published:** unknown-date

(HTML index entry — open URL for full text; do not invent body content.)

### 268. 2026 Us Midterms

- **Publisher:** Anthropic (`anthropic-news`)
- **URL:** https://www.anthropic.com/news/2026-us-midterms
- **Published:** unknown-date

(HTML index entry — open URL for full text; do not invent body content.)

### 269. Safeguards

- **Publisher:** Anthropic (`anthropic-news`)
- **URL:** https://www.anthropic.com/news/safeguards
- **Published:** unknown-date

(HTML index entry — open URL for full text; do not invent body content.)

### 270. Singapore Office Opening

- **Publisher:** Anthropic (`anthropic-news`)
- **URL:** https://www.anthropic.com/news/singapore-office-opening
- **Published:** unknown-date

(HTML index entry — open URL for full text; do not invent body content.)

### 271. Distillation Defenses

- **Publisher:** Anthropic (`anthropic-news`)
- **URL:** https://www.anthropic.com/news/distillation-defenses
- **Published:** unknown-date

(HTML index entry — open URL for full text; do not invent body content.)

### 272. Anthropic Cyber Mission

- **Publisher:** Anthropic (`anthropic-news`)
- **URL:** https://www.anthropic.com/news/anthropic-cyber-mission
- **Published:** unknown-date

(HTML index entry — open URL for full text; do not invent body content.)

### 273. 2026 Usage Policy Update

- **Publisher:** Anthropic (`anthropic-news`)
- **URL:** https://www.anthropic.com/news/2026-usage-policy-update
- **Published:** unknown-date

(HTML index entry — open URL for full text; do not invent body content.)

### 274. Genesis Mission Commitment

- **Publisher:** Anthropic (`anthropic-news`)
- **URL:** https://www.anthropic.com/news/genesis-mission-commitment
- **Published:** unknown-date

(HTML index entry — open URL for full text; do not invent body content.)

### 275. Cyber Verification Program

- **Publisher:** Anthropic (`anthropic-news`)
- **URL:** https://www.anthropic.com/news/cyber-verification-program
- **Published:** unknown-date

(HTML index entry — open URL for full text; do not invent body content.)

### 276. Claude Frontier Academy

- **Publisher:** Anthropic (`anthropic-news`)
- **URL:** https://www.anthropic.com/news/claude-frontier-academy
- **Published:** unknown-date

(HTML index entry — open URL for full text; do not invent body content.)

### 277. Mistral Crash Dynamics

- **Publisher:** Mistral (`mistral-news`)
- **URL:** https://mistral.ai/news/mistral-crash-dynamics/
- **Published:** unknown-date

(HTML index entry — open URL for full text; do not invent body content.)

### 278. Rss

- **Publisher:** Mistral (`mistral-news`)
- **URL:** https://mistral.ai/news/rss
- **Published:** unknown-date

(HTML index entry — open URL for full text; do not invent body content.)

### 279. Keyrings Textorca Watermark

- **Publisher:** Mistral (`mistral-news`)
- **URL:** https://mistral.ai/news/keyrings-textorca-watermark/
- **Published:** unknown-date

(HTML index entry — open URL for full text; do not invent body content.)

### 280. Content Authenticity

- **Publisher:** Mistral (`mistral-news`)
- **URL:** https://mistral.ai/news/content-authenticity/
- **Published:** unknown-date

(HTML index entry — open URL for full text; do not invent body content.)

### 281. Glm 5 4

- **Publisher:** Mistral (`mistral-news`)
- **URL:** https://mistral.ai/news/glm-5-4/
- **Published:** unknown-date

(HTML index entry — open URL for full text; do not invent body content.)

### 282. Voxtral Transcribe 3 Tech Deep Dive

- **Publisher:** Mistral (`mistral-news`)
- **URL:** https://mistral.ai/news/voxtral-transcribe-3-tech-deep-dive/
- **Published:** unknown-date

(HTML index entry — open URL for full text; do not invent body content.)

### 283. Mistral Multimodal Embed

- **Publisher:** Mistral (`mistral-news`)
- **URL:** https://mistral.ai/news/mistral-multimodal-embed/
- **Published:** unknown-date

(HTML index entry — open URL for full text; do not invent body content.)

### 284. Build With Studio

- **Publisher:** Mistral (`mistral-news`)
- **URL:** https://mistral.ai/news/build-with-studio/
- **Published:** unknown-date

(HTML index entry — open URL for full text; do not invent body content.)

### 285. Mistral Large 4 Oss

- **Publisher:** Mistral (`mistral-news`)
- **URL:** https://mistral.ai/news/mistral-large-4-oss/
- **Published:** unknown-date

(HTML index entry — open URL for full text; do not invent body content.)

### 286. Mistral Nvidia Ai For Industrial Engineering

- **Publisher:** Mistral (`mistral-news`)
- **URL:** https://mistral.ai/news/mistral-nvidia-ai-for-industrial-engineering/
- **Published:** unknown-date

(HTML index entry — open URL for full text; do not invent body content.)

### 287. Voxtral 3

- **Publisher:** Mistral (`mistral-news`)
- **URL:** https://mistral.ai/news/voxtral-3/
- **Published:** unknown-date

(HTML index entry — open URL for full text; do not invent body content.)

### 288. Timestral

- **Publisher:** Mistral (`mistral-news`)
- **URL:** https://mistral.ai/news/timestral/
- **Published:** unknown-date

(HTML index entry — open URL for full text; do not invent body content.)

### 289. Mistral Large 4

- **Publisher:** Mistral (`mistral-news`)
- **URL:** https://mistral.ai/news/mistral-large-4/
- **Published:** unknown-date

(HTML index entry — open URL for full text; do not invent body content.)

### 290. Hallo Deutschland

- **Publisher:** Mistral (`mistral-news`)
- **URL:** https://mistral.ai/news/hallo-deutschland/
- **Published:** unknown-date

(HTML index entry — open URL for full text; do not invent body content.)

### 291. Mistral X Mozilla

- **Publisher:** Mistral (`mistral-news`)
- **URL:** https://mistral.ai/news/mistral-x-mozilla/
- **Published:** unknown-date

(HTML index entry — open URL for full text; do not invent body content.)

### 292. Mistral X Cloudera

- **Publisher:** Mistral (`mistral-news`)
- **URL:** https://mistral.ai/news/mistral-x-cloudera/
- **Published:** unknown-date

(HTML index entry — open URL for full text; do not invent body content.)

### 293. Legacy Code Modernization

- **Publisher:** Mistral (`mistral-news`)
- **URL:** https://mistral.ai/news/legacy-code-modernization/
- **Published:** unknown-date

(HTML index entry — open URL for full text; do not invent body content.)

### 294. Mistral Makes Sovereign Open Weight Ai To Frontier

- **Publisher:** Mistral (`mistral-news`)
- **URL:** https://mistral.ai/news/mistral-makes-sovereign-open-weight-ai-to-frontier/
- **Published:** unknown-date

(HTML index entry — open URL for full text; do not invent body content.)

### 295. Mistral X Humain

- **Publisher:** Mistral (`mistral-news`)
- **URL:** https://mistral.ai/news/mistral-x-humain/
- **Published:** unknown-date

(HTML index entry — open URL for full text; do not invent body content.)

### 296. Agentic Search

- **Publisher:** Mistral (`mistral-news`)
- **URL:** https://mistral.ai/news/agentic-search/
- **Published:** unknown-date

(HTML index entry — open URL for full text; do not invent body content.)

### 297. Regional Inference Open Models New Compute

- **Publisher:** Mistral (`mistral-news`)
- **URL:** https://mistral.ai/news/regional-inference-open-models-new-compute/
- **Published:** unknown-date

(HTML index entry — open URL for full text; do not invent body content.)

### 298. Shieldstral

- **Publisher:** Mistral (`mistral-news`)
- **URL:** https://mistral.ai/news/shieldstral/
- **Published:** unknown-date

(HTML index entry — open URL for full text; do not invent body content.)

### 299. Manage Prompts And Skills In Studio

- **Publisher:** Mistral (`mistral-news`)
- **URL:** https://mistral.ai/news/manage-prompts-and-skills-in-studio/
- **Published:** unknown-date

(HTML index entry — open URL for full text; do not invent body content.)

### 300. Robostral Navigate

- **Publisher:** Mistral (`mistral-news`)
- **URL:** https://mistral.ai/news/robostral-navigate/
- **Published:** unknown-date

(HTML index entry — open URL for full text; do not invent body content.)

### 301. Leanstral 1 5

- **Publisher:** Mistral (`mistral-news`)
- **URL:** https://mistral.ai/news/leanstral-1-5/
- **Published:** unknown-date

(HTML index entry — open URL for full text; do not invent body content.)

### 302. More Control Over Connectors

- **Publisher:** Mistral (`mistral-news`)
- **URL:** https://mistral.ai/news/more-control-over-connectors/
- **Published:** unknown-date

(HTML index entry — open URL for full text; do not invent body content.)

### 303. Ocr 4

- **Publisher:** Mistral (`mistral-news`)
- **URL:** https://mistral.ai/news/ocr-4/
- **Published:** unknown-date

(HTML index entry — open URL for full text; do not invent body content.)

### 304. Ai Now Summit 2026

- **Publisher:** Mistral (`mistral-news`)
- **URL:** https://mistral.ai/news/ai-now-summit-2026/
- **Published:** unknown-date

(HTML index entry — open URL for full text; do not invent body content.)

### 305. Vibe Agent

- **Publisher:** Mistral (`mistral-news`)
- **URL:** https://mistral.ai/news/vibe-agent/
- **Published:** unknown-date

(HTML index entry — open URL for full text; do not invent body content.)

### 306. Search Toolkit

- **Publisher:** Mistral (`mistral-news`)
- **URL:** https://mistral.ai/news/search-toolkit/
- **Published:** unknown-date

(HTML index entry — open URL for full text; do not invent body content.)

### 307. Introducing Physics Ai At Mistral

- **Publisher:** Mistral (`mistral-news`)
- **URL:** https://mistral.ai/news/introducing-physics-ai-at-mistral/
- **Published:** unknown-date

(HTML index entry — open URL for full text; do not invent body content.)

### 308. Physics Ai Research

- **Publisher:** Mistral (`mistral-news`)
- **URL:** https://mistral.ai/news/physics-ai-research/
- **Published:** unknown-date

(HTML index entry — open URL for full text; do not invent body content.)

### 309. Accelerate Ai Native Industry

- **Publisher:** Mistral (`mistral-news`)
- **URL:** https://mistral.ai/news/accelerate-ai-native-industry/
- **Published:** unknown-date

(HTML index entry — open URL for full text; do not invent body content.)

### 310. Vibe Remote Agents Mistral Medium 3 5

- **Publisher:** Mistral (`mistral-news`)
- **URL:** https://mistral.ai/news/vibe-remote-agents-mistral-medium-3-5/
- **Published:** unknown-date

(HTML index entry — open URL for full text; do not invent body content.)

### 311. Connectors

- **Publisher:** Mistral (`mistral-news`)
- **URL:** https://mistral.ai/news/connectors/
- **Published:** unknown-date

(HTML index entry — open URL for full text; do not invent body content.)

### 312. Workflows

- **Publisher:** Mistral (`mistral-news`)
- **URL:** https://mistral.ai/news/workflows/
- **Published:** unknown-date

(HTML index entry — open URL for full text; do not invent body content.)

### 313. Voxtral Tts

- **Publisher:** Mistral (`mistral-news`)
- **URL:** https://mistral.ai/news/voxtral-tts/
- **Published:** unknown-date

(HTML index entry — open URL for full text; do not invent body content.)

### 314. Forge

- **Publisher:** Mistral (`mistral-news`)
- **URL:** https://mistral.ai/news/forge/
- **Published:** unknown-date

(HTML index entry — open URL for full text; do not invent body content.)

### 315. Mistral Small 4

- **Publisher:** Mistral (`mistral-news`)
- **URL:** https://mistral.ai/news/mistral-small-4/
- **Published:** unknown-date

(HTML index entry — open URL for full text; do not invent body content.)

### 316. Mistral Ai And Nvidia Partner To Accelerate Open Frontier Models

- **Publisher:** Mistral (`mistral-news`)
- **URL:** https://mistral.ai/news/mistral-ai-and-nvidia-partner-to-accelerate-open-frontier-models/
- **Published:** unknown-date

(HTML index entry — open URL for full text; do not invent body content.)

_Total entries: 316_