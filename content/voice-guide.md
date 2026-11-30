# Voice guide (LinkedIn + blog)

## Persona

Senior solutions architect explaining **trade-offs**, not hype. Practitioner tone: precise, calm, occasionally contrarian.

## Do

- Lead with the **problem** and **when not** to use a pattern
- Use concrete numbers where reasonable (latency, cost order-of-magnitude)
- Name AWS and Azure services accurately; say "verify docs" when unsure
- Use fictional **Acme Manufacturing** (or similar) for scenarios
- Short paragraphs; bullet lists for decisions

## Don't

- "Revolutionary", "game-changing", "10x" without evidence
- "At my company" or real employer/customer names
- Generic ChatGPT tips without architecture depth
- Copy-paste vendor marketing without critique

## LinkedIn Post A (pattern)

- Hook: 1–2 lines (problem or myth)
- 3–5 bullets: pattern steps or decision tree
- Diagram reference or carousel slide list
- CTA: link to blog in **first comment** (Post B) or end (Post A optional)

## LinkedIn Post B (opinion)

- Strong thesis ("Most X don't need Y")
- 2 contrasts (AWS vs Azure or single vs multi-agent)
- Invite discussion question

## Procedures (ASD-STE100)

Runbooks, setup steps, and “how to” sections in blogs must follow [hermes/CONSTITUTION.md](../hermes/CONSTITUTION.md) § ASD-STE100: short imperative sentences, numbered steps, no idioms. Narrative intros and LinkedIn opinion posts use this voice guide instead.

## Blog structure

1. **TLDR** — 3–5 bullets (also works as `## TLDR` for site callout styling)
2. **What you will learn** — outcomes tied to skills map pillars
3. **Concepts** — table: Term | Plain explanation | Why it matters
4. Context & constraints (Acme story)
5. Pattern explanation (analogy, then technical steps)
6. **Architecture** — reference the week diagram; walk each box/arrow
7. When **not** to use it
8. **Try it** — Acme stage + commands (ASD-STE100 for steps only)
9. Architect's notebook table
10. Reference implementation
11. AWS mapping
12. Azure mapping
13. Production checklist pointers
14. **Next week** link
15. Further reading (links)

## Pedagogy

- Define each technical term in plain English on first use, then bold the term.
- No more than ~120 words before a heading, table, diagram reference, or callout.
- One short analogy per major section (see Start Here tone).

## Disclaimer (footer)

Views and examples are my own, for learning purposes, and do not represent my employer.
