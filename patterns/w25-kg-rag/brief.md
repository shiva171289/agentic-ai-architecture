# Brief — w25

**Pattern:** Knowledge-graph RAG  
**Level:** Practitioner  
**Mapping focus:** Neptune vs Cosmos DB

## Problem

Acme links Widget Pro symptoms to return policy nodes.

## Hook

Knowledge-graph RAG traverses product–symptom–policy edges before generation.

## Decision thrust

Query graph for symptom `overheating` → model SKUs → link warranty clause.

## Top failure mode

Graph stale — correct traversal, wrong policy node.

## Sources to verify (web / corpus)

- GraphRAG Microsoft research
- Amazon Neptune graph queries — verify

## Out of scope this week

Production hardening (w28+), multi-cloud reference (w51), and ERP integrations (w41+).
