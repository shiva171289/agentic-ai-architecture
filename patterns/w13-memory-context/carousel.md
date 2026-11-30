# Carousel — w13

1. Problem on the Acme desk: Acme persists thread summary for returning customers on the support portal.
2. Pattern: Memory & context engineering
3. Decision: Store customer thread summary + last N messages; summarize when token budget is exceeded.
4. Failure mode to design against: Unbounded context — cost and hallucinated history.
5. AWS / Azure: see cloud-mapping.md
6. Try it: patterns/w13-memory-context/code
7. Next lesson on the course map
