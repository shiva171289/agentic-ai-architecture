"""Week w30 — Agent identity: every agent gets its own non-human principal.

An agent is a first-class identity, not a shared execution role. It
authenticates with a short-lived, keyless, federated credential, and every call
records *which agent acted, on whose behalf, this session*. The identity is
enforced outside the agent — in the credential issuer and the audit log — not in
its config.
"""

from __future__ import annotations

import time
from dataclasses import dataclass, field

# A distinct non-human principal per agent. Not one shared execution role: a
# shared role collapses every agent into one identity, so no denial can be
# attributed to a caller and W29's per-agent scopes have nothing to bind to.
AGENT_PRINCIPALS: dict[str, str] = {
    "supervisor": "acme.agent.supervisor",
    "policy": "acme.agent.policy",
    "order": "acme.agent.order",
    "refund": "acme.agent.refund",
}

# The workload identity the platform already trusts. Keyless federation
# exchanges it for a short-lived token — there is no long-lived key in config.
WORKLOAD_IDENTITY = "acme.workload.support-fleet"

# Credentials are short-lived by default (order of minutes, not days).
DEFAULT_TTL_SECONDS = 300


@dataclass(frozen=True)
class AgentPrincipal:
    """A distinct non-human identity, attached to the actor, not the deployment."""

    agent_id: str
    name: str


@dataclass(frozen=True)
class Credential:
    """A short-lived, keyless credential bound to one agent's principal."""

    subject: str
    audience: str
    issued_at: float
    ttl_seconds: int
    keyless: bool = True

    def is_expired(self, now: float) -> bool:
        return now >= self.issued_at + self.ttl_seconds

    def seconds_left(self, now: float) -> float:
        return max(0.0, (self.issued_at + self.ttl_seconds) - now)


class CredentialIssuer:
    """Keyless federation: exchange the workload identity for a short-lived token.

    The issuer is the relying party's trust anchor. It mints a credential bound
    to the agent's own principal — never a shared one — and can revoke it at any
    time, independent of the agent's deployment.
    """

    def __init__(
        self,
        ttl_seconds: int = DEFAULT_TTL_SECONDS,
        clock=time.monotonic,
    ) -> None:
        self.ttl_seconds = ttl_seconds
        self._clock = clock
        self._revoked: set[str] = set()
        self._federated: list[str] = []
        self.mints = 0

    def mint(self, principal: AgentPrincipal, audience: str) -> Credential:
        if principal.agent_id in self._revoked:
            raise PermissionError(f"principal {principal.agent_id!r} is revoked")
        self._federated.append(principal.agent_id)
        self.mints += 1
        return Credential(
            subject=principal.agent_id,
            audience=audience,
            issued_at=self._clock(),
            ttl_seconds=self.ttl_seconds,
            keyless=True,
        )

    def revoke(self, principal: AgentPrincipal) -> None:
        """Revoke a principal without redeploying the agent."""
        self._revoked.add(principal.agent_id)

    def federated_identities(self) -> tuple[str, ...]:
        """Which principals have been minted — the inventory to govern and expire."""
        return tuple(self._federated)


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


class AuditLog:
    """Every call records the actor, the caller it acts for, and the session."""

    def __init__(self) -> None:
        self.records: list[AuditRecord] = []

    def record(
        self,
        actor: str,
        on_behalf_of: str,
        session: str,
        tool: str,
        decision: str,
    ) -> AuditRecord:
        entry = AuditRecord(actor, on_behalf_of, session, tool, decision)
        self.records.append(entry)
        return entry


class TokenCache:
    """Refresh resilience: cache-on-failure, consistent timing, automatic recovery.

    A transient refresh failure must not halt the agent. On failure the cache
    keeps serving the last good credential until a retry succeeds.
    """

    def __init__(self, issuer: CredentialIssuer, skew_seconds: int = 30) -> None:
        self.issuer = issuer
        self.skew_seconds = skew_seconds
        self._cached: Credential | None = None
        self.refreshes = 0
        self.cache_hits = 0

    def _fresh(self, credential: Credential, now: float) -> bool:
        # Refresh before expiry, inside the skew window, at a consistent time.
        return credential.seconds_left(now) > self.skew_seconds

    def token_for(
        self,
        principal: AgentPrincipal,
        audience: str,
        now: float,
        refresh_ok: bool = True,
    ) -> Credential:
        cached = self._cached
        if cached is not None and cached.audience == audience and self._fresh(cached, now):
            self.cache_hits += 1
            return cached
        if (
            not refresh_ok
            and cached is not None
            and cached.audience == audience
            and not cached.is_expired(now)
        ):
            # Transient failure: keep using the cached credential, do not halt.
            self.cache_hits += 1
            return cached
        self.refreshes += 1
        self._cached = self.issuer.mint(principal, audience)
        return self._cached


def principal_for(agent_role: str) -> AgentPrincipal:
    """The distinct principal for this agent role — never a shared execution role."""
    return AgentPrincipal(
        agent_id=AGENT_PRINCIPALS.get(agent_role, f"acme.agent.{agent_role}"),
        name=agent_role,
    )


@dataclass
class RunResult:
    output: str
    steps: list[str] = field(default_factory=list)
    audit: AuditRecord | None = None


def run_pattern(
    agent_role: str,
    caller: str,
    session: str,
    tool: str,
    audience: str = "orders-db",
    issuer: CredentialIssuer | None = None,
) -> RunResult:
    """Mint the agent's own short-lived credential and record the audit actor."""
    steps = ["mint_keyless_short_lived_credential", "record_audit_actor"]
    issuer = issuer or CredentialIssuer()
    principal = principal_for(agent_role)
    credential = issuer.mint(principal, audience)
    log = AuditLog()
    record = log.record(
        actor=principal.agent_id,
        on_behalf_of=caller,
        session=session,
        tool=tool,
        decision="allow",
    )
    output = (
        f"actor={principal.agent_id} keyless={credential.keyless} "
        f"ttl={credential.ttl_seconds}s audience={credential.audience} "
        f"on_behalf_of={caller} session={session} tool={tool}"
    )
    return RunResult(output, steps, record)
