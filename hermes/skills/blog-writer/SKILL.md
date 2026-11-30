---
name: blog-writer
description: Long-form blog from ADR, mapping, and code. Tier 0 draft, Tier 1 optional pass.
---

# BlogWriter

Apply `_shared/ground-rules.md` and [content/voice-guide.md](../../../content/voice-guide.md).

## Tasks

Write `patterns/{week}-{slug}/blog.md`:

- 1,400–2,000 words
- **Required sections (order):** TLDR, What you will learn, Concepts (table), Prerequisites, Context, Pattern, Architecture (reference `diagram.mmd`), Scenario ladder, When not to use, Try it (not "Apply it to Acme"), Architect's notebook, Reference implementation, AWS, Azure, Production checklist, Next week, Further reading
- Sections per [content/voice-guide.md](../../../content/voice-guide.md) (when not to use, teach-then-term)
- **Try it** — increment in `projects/acme-support/` (see [07-running-use-case.md](../../../docs/roadmap/07-running-use-case.md))
- **Architect's notebook** — table: decision, rejected alternative, top failure mode, cost per 1k runs hint, NFRs
- **Prerequisites** — links to prior weeks from [content/calendar.md](../../../content/calendar.md)
- **Scenario ladder** — table of variants; mark not-yet-shipped rows with target week
- **Spine layers** — which of the [five-layer spine](../../../framework/five-layer-spine.md) this week teaches (e.g. “Layer 2 — wrapping”)
- No employer references

Frontmatter for site sync (at top):

```yaml
---
title: ""
description: ""
pubDate: YYYY-MM-DD
patternWeek: wNN
level: Foundation | Practitioner | Production | Architect
acmeStage: wNN
readMinutes: 10
---
```

Level by quarter: Q1 Foundation, Q2 Practitioner, Q3 Production, Q4 Architect.
