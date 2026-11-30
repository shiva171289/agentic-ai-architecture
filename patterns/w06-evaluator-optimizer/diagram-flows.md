# Diagram flows — w06 evaluator-optimizer

| Flow | Behavior |
|------|----------|
| Pass on first draft | Critic passes → ship with one generate + one eval |
| Rewrite once | Violations → targeted rewrite → critic again |
| Cap hit | Max iterations → escalate or safe fallback |

See `diagram.mmd`.