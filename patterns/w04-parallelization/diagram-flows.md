# Diagram flows — w04 parallelization

| Flow | Behavior |
|------|----------|
| Dual lookup | Policy + order futures → merge → answer |
| Single lookup | Same code path when order not needed (empty branch) |
| Dependency violation | If B needs A, do not parallelize — stay sequential |

See `diagram.mmd`.