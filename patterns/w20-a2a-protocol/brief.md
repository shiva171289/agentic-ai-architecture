# Brief — w20

**Pattern:** Agent-to-agent (A2A)  
**Level:** Practitioner  
**Mapping focus:** Inter-agent APIs

## Problem

Acme defines `RequestParts` and `PartsQuote` message contracts.

## Hook

Agent-to-agent messages need schemas, correlation IDs, and timeouts.

## Decision thrust

Post typed messages between PolicyAgent and LogisticsAgent APIs.

## Top failure mode

Untyped strings — agents misparse each other's outputs.

## Sources to verify (web / corpus)

- Google A2A protocol announcement — typed agent messages
- JSON Schema for inter-agent contracts

## Out of scope this week

Production hardening (w28+), multi-cloud reference (w51), and ERP integrations (w41+).
