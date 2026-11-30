# Carousel — w10

1. Problem on the Acme desk: Acme wires read-only order lookup with explicit allowlist and argument validation.
2. Pattern: Tool calling
3. Decision: Expose `get_order_status` as the first write-free tool with strict schema validation.
4. Failure mode to design against: Model invents parameters — blocked only if schema check is enforced in code.
5. AWS / Azure: see cloud-mapping.md
6. Try it: patterns/w10-tool-calling/code
7. Next lesson on the course map
