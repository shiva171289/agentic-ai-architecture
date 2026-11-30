# Brief — w10

**Pattern:** Tool calling  
**Level:** Foundation  
**Mapping focus:** Lambda vs Functions

## Problem

Acme wires read-only order lookup with explicit allowlist and argument validation.

## Hook

Tool calling is the contract layer: typed names, JSON schema, and a pre-execution check.

## Decision thrust

Expose `get_order_status` as the first write-free tool with strict schema validation.

## Top failure mode

Model invents parameters — blocked only if schema check is enforced in code.

## Sources to verify (web / corpus)

- OpenAI function calling / tool use schema docs
- Gorilla — API hallucination risk
- Bedrock Converse API toolConfig — verify parameter

## Out of scope this week

Production hardening (w28+), multi-cloud reference (w51), and ERP integrations (w41+).
