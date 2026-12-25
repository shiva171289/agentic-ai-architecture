"""w30 — Agent identity: each Acme specialist acts as its own principal."""

import pytest

from core.identity import (
    AGENT_PRINCIPALS,
    DEFAULT_TTL_SECONDS,
    WORKLOAD_IDENTITY,
    IdentityProvider,
)


class FakeClock:
    def __init__(self, start: float = 1000.0) -> None:
        self.now = start

    def __call__(self) -> float:
        return self.now

    def advance(self, seconds: float) -> None:
        self.now += seconds


def test_each_specialist_has_a_distinct_principal():
    assert len(set(AGENT_PRINCIPALS.values())) == len(AGENT_PRINCIPALS)
    provider = IdentityProvider()
    assert provider.principal_of("refund") == "acme.agent.refund"
    assert provider.principal_of("policy") != provider.principal_of("refund")


def test_the_shared_workload_identity_is_not_a_per_agent_principal():
    # The shared role was the problem; the workload identity is only the trust
    # anchor the agents federate from.
    assert WORKLOAD_IDENTITY not in AGENT_PRINCIPALS.values()


def test_credential_is_keyless_and_short_lived():
    provider = IdentityProvider()
    credential = provider.mint("refund", "refund-service")
    assert credential.keyless is True
    assert credential.subject == "acme.agent.refund"
    assert credential.ttl_seconds == DEFAULT_TTL_SECONDS


def test_credential_expires_after_its_ttl():
    clock = FakeClock()
    provider = IdentityProvider(ttl_seconds=300, clock=clock)
    credential = provider.mint("order", "orders-db")
    assert credential.is_expired(clock.now) is False
    clock.advance(301)
    assert credential.is_expired(clock.now) is True


def test_revoked_principal_cannot_mint_a_credential():
    provider = IdentityProvider()
    provider.revoke("refund")
    with pytest.raises(PermissionError):
        provider.mint("refund", "refund-service")


def test_audit_line_names_actor_on_behalf_of_and_session():
    provider = IdentityProvider()
    record = provider.record(
        role="refund",
        on_behalf_of="customer-4821",
        session="sess-7f3a",
        tool="refund_order",
        decision="allow",
    )
    assert "actor=acme.agent.refund" in record.line()
    assert "on_behalf_of=customer-4821" in record.line()
    assert "session=sess-7f3a" in record.line()


def test_each_call_is_attributed_to_the_calling_agent():
    provider = IdentityProvider()
    provider.record("policy", "customer-4821", "sess-7f3a", "search_policy", "allow")
    provider.record("logistics", "customer-4821", "sess-7f3a", "get_order_status", "allow")
    actors = [r.actor for r in provider.audit]
    assert actors == ["acme.agent.policy", "acme.agent.logistics"]
    assert len(set(actors)) == 2
