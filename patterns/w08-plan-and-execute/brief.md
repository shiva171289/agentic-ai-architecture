# Brief — w08

**Pattern:** Plan-and-execute  
**Level:** Foundation  
**Mapping focus:** Long-running planners

## Problem

Acme plans a replacement-parts flow: verify warranty → check inventory → create shipment.

## Hook

The planner writes an ordered checklist once; the executor runs each step with fixed tools.

## Decision thrust

Separate plan generation from execution so humans can approve plans before side effects.

## Top failure mode

Plan drift — the executor invents steps not in the approved plan.

## Sources to verify (web / corpus)

- Anthropic Building effective agents — plan in code where steps are fixed
- LangGraph plan-and-execute tutorials — verify current docs
- LLMCompiler / plan-and-execute survey papers — plan drift mitigation

## Out of scope this week

Production hardening (w28+), multi-cloud reference (w51), and ERP integrations (w41+).
