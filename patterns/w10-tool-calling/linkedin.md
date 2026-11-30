# LinkedIn — w10

## Post A (pattern)

Hook: Tool calling is the contract layer: typed names, JSON schema, and a pre-execution check.

- Expose `get_order_status` as the first write-free tool with strict schema validation.
- Acme: Acme wires read-only order lookup with explicit allowlist and argument validation.
- Failure mode: Model invents parameters — blocked only if schema check is enforced in code.
- Diagram: patterns/w10-tool-calling/diagram.mmd

CTA: full lesson on the blog (link in first comment).

## Post B (opinion)

Most teams adopt Tool calling before they can attribute failures per step. Measure the failure mode first, then widen permissions.
