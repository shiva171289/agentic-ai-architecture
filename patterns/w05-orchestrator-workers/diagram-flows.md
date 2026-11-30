# Diagram flows — w05 orchestrator-workers

| Flow | Behavior |
|------|----------|
| Plan + delegate | Orchestrator selects workers per request |
| Over-fetch | Too many workers — cap fan-out and cost |
| Under-fetch | Missing worker — caught by merge completeness checks |

See `diagram.mmd`.