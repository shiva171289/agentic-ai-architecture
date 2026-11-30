# Diagram flows — w03 routing

| Flow | Behavior |
|------|----------|
| Fast path | Short FAQ → fast model after classify + retrieve |
| Capable path | Dispute / long / `other` intent → capable model |
| Mis-route | Wrong tier — detect with per-path golden questions |

See `diagram.mmd`.