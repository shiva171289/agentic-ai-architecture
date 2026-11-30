# LinkedIn — w18

## Post A (pattern)

Hook: A blackboard is shared mutable state that specialists read and write under locks.

- Use a refund investigation board storing evidence, hypotheses, and status.
- Acme: Acme blackboard tracks refund case 7041 with append-only evidence log.
- Failure mode: Race conditions — two agents overwrite conclusions.
- Diagram: patterns/w18-blackboard/diagram.mmd

CTA: full lesson on the blog (link in first comment).

## Post B (opinion)

Most teams adopt Blackboard before they can attribute failures per step. Measure the failure mode first, then widen permissions.
