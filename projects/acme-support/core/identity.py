"""w30 — Agent identity: each Acme specialist acts as its own non-human principal.

W29 scoped *what* each specialist may do. W30 names *who* the specialist is when
it acts: a distinct principal per agent (not a shared execution role), a
short-lived keyless credential minted by federation, and an audit actor line on
every call — "which agent acted, on whose behalf, this session".

Reads and writes stay scoped by w29; writes still wait on the w24 approval gate.
"""

from __future__ import annotations

import time
from dataclasses import dataclass, field

# A distinct non-human principal per specialist. This replaces the shared
# execution role that collapsed every agent into one identity, so a denial is
# attributable to a caller and w29's per-agent scopes have something to bind to.
AGENT_PRINCIPALS: dict[str, str] = {
    "supervisor": "acme.agent.supervisor",
    "policy": "acme.agent.policy",
    "logistics": "acme.agent.logistics",
    "refund": "acme.agent.refund",
}

# The workload identity the platform already trusts. Keyless federation
# exchanges it for a short-lived token — no long-lived key sits in agent config.
WORKLOAD_IDENTITY = "acme.workload.support-fleet"

DEFAULT_TTL_SECONDS = 300


@dataclass(frozen=True)
class Credential:
    """A short-lived, keyless credential bound to one agent's own principal."""

    subject: str
    audience: str
    issued_at: float
    ttl_seconds: int
    keyless: bool = True

    def is_expired(self, now: float) -> bool:
        return now >= self.issued_at + self.ttl_seconds


@dataclass(frozen=True)
class AuditRecord:
    """The audit actor line: which agent acted, on whose behalf, this session."""

    actor: str
    on_behalf_of: str
    session: str
    tool: str
    decision: str

    def line(self) -> str:
        return (
            f"actor={self.actor} on_behalf_of={self.on_behalf_of} "
            f"session={self.session} tool={self.tool} decision={self.decision}"
        )


class IdentityProvider:
    """Mints short-lived, keyless credentials and records the audit actor.

    The identity is enforced outside the agent: the provider is the relying
    party's trust anchor and can revoke a principal without redeploying the
    agent.
    """

    def __init__(
        self,
        ttl_seconds: int = DEFAULT_TTL_SECONDS,
        clock=time.monotonic,
    ) -> None:
        self.ttl_seconds = ttl_seconds
        self._clock = clock
        self._revoked: set[str] = set()
        self.audit: list[AuditRecord] = []

    def principal_of(self, role: str) -> str:
        return AGENT_PRINCIPALS.get(role, f"acme.agent.{role}")

    def mint(self, role: str, audience: str) -> Credential:
        """Mint the caller's own short-lived credential by federation."""
        principal = self.principal_of(role)
        if principal in self._revoked:
            raise PermissionError(f"principal {principal!r} is revoked")
        return Credential(
            subject=principal,
            audience=audience,
            issued_at=self._clock(),
            ttl_seconds=self.ttl_seconds,
            keyless=True,
        )

    def revoke(self, role: str) -> None:
        """Revoke a principal independent of the agent's deployment."""
        self._revoked.add(self.principal_of(role))

    def record(
        self,
        role: str,
        on_behalf_of: str,
        session: str,
        tool: str,
        decision: str,
    ) -> AuditRecord:
        entry = AuditRecord(
            actor=self.principal_of(role),
            on_behalf_of=on_behalf_of,
            session=session,
            tool=tool,
            decision=decision,
        )
        self.audit.append(entry)
        return entry
