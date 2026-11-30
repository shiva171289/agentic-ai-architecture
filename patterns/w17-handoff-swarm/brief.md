# Brief — w17

**Pattern:** Handoff & swarm  
**Level:** Practitioner  
**Mapping focus:** Session handoff

## Problem

Acme hands high-anger threads to human tier-2 with full trace attached.

## Hook

Handoffs move session state to humans or peer agents with an explicit payload.

## Decision thrust

Define a handoff envelope: customer ID, thread summary, open actions.

## Top failure mode

Context loss at handoff — human starts cold.

## Sources to verify (web / corpus)

- OpenAI Agents SDK handoff patterns
- Human agent transfer payloads in contact center APIs

## Out of scope this week

Production hardening (w28+), multi-cloud reference (w51), and ERP integrations (w41+).
