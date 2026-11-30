# Brief — w15

**Pattern:** Supervisor pattern  
**Level:** Practitioner  
**Mapping focus:** Multi-agent runtime

## Problem

Acme supervisor sends warranty questions to PolicyWorker and shipping to LogisticsWorker.

## Hook

A supervisor routes work to specialist workers with narrow prompts and tools.

## Decision thrust

Introduce a supervisor that delegates policy vs logistics sub-agents.

## Top failure mode

Supervisor does the work itself — no specialization benefit.

## Sources to verify (web / corpus)

- OpenAI multi-agent supervisor pattern cookbooks
- LangGraph supervisor node examples
- VMAO verifier at orchestration level

## Out of scope this week

Production hardening (w28+), multi-cloud reference (w51), and ERP integrations (w41+).
