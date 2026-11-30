# Diagram flows — w02 prompt chaining

| Flow | Steps |
|------|--------|
| Happy path | Classify → retrieve → answer with billing/product/other prompt |
| Mis-route | Wrong intent → wrong policy tone — caught by per-intent golden tests |
| Tool gated | Answer path blocks tools unless `allow_tools` is true |

See `diagram.mmd` for the logical view.