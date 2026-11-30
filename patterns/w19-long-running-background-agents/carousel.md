# Carousel — w19

1. Problem on the Acme desk: Acme case agent resumes order investigation after worker restart.
2. Pattern: Long-running background agents
3. Decision: Run durable case agents with explicit checkpoint after each external call.
4. Failure mode to design against: Duplicate side effects after replay without idempotent tools.
5. AWS / Azure: see cloud-mapping.md
6. Try it: patterns/w19-long-running-background-agents/code
7. Next lesson on the course map
