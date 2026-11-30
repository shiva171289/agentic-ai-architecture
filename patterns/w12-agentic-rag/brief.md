# Brief — w12

**Pattern:** Agentic RAG  
**Level:** Foundation  
**Mapping focus:** Knowledge Bases vs AI Search

## Problem

Acme adds a search gate before hybrid retrieval ships in later quarters.

## Hook

The model decides when retrieval is worth the latency cost.

## Decision thrust

Let the agent skip search when the thread already has policy text attached.

## Top failure mode

Search spam — agent retrieves on every turn.

## Sources to verify (web / corpus)

- Self-RAG / Active RAG papers — when to retrieve
- AWS Bedrock Knowledge Bases agentic retrieval — verify
- Azure AI Search agentic retrieval patterns — verify

## Out of scope this week

Production hardening (w28+), multi-cloud reference (w51), and ERP integrations (w41+).
