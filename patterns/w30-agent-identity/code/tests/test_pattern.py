"""w30 — Agent identity: a distinct, keyless, attributable principal per agent."""

import pytest

from core.llm import MockLLM
from core.pattern import (
    AGENT_PRINCIPALS,
    DEFAULT_TTL_SECONDS,
    WORKLOAD_IDENTITY,
    AuditLog,
    CredentialIssuer,
    TokenCache,
    principal_for,
    run_pattern,
)


class FakeClock:
    def __init__(self, start: float = 1000.0) -> None:
        self.now = start

    def __call__(self) -> float:
        return self.now

    def advance(self, seconds: float) -> None:
        self.now += seconds


def test_each_agent_gets_a_distinct_principal():
    assert AGENT_PRINCIPALS["supervisor"] != AGENT_PRINCIPALS["refund"]
    assert len(set(AGENT_PRINCIPALS.values())) == len(AGENT_PRINCIPALS)
    assert principal_for("refund").agent_id == "acme.agent.refund"


def test_identity_is_attached_to_the_actor_not_the_deployment():
    # The shared workload identity is the thing the platform already trusts; it
    # must not itself be one of the per-agent principals.
    assert WORKLOAD_IDENTITY not in AGENT_PRINCIPALS.values()


def test_credential_is_keyless_and_short_lived():
    issuer = CredentialIssuer()
    credential = issuer.mint(principal_for("policy"), "policy-store")
    assert credential.keyless is True
    assert credential.ttl_seconds == DEFAULT_TTL_SECONDS
    assert 0 < credential.ttl_seconds <= 900


def test_credential_expires_after_its_ttl():
    clock = FakeClock()
    issuer = CredentialIssuer(ttl_seconds=300, clock=clock)
    credential = issuer.mint(principal_for("order"), "orders-db")
    assert credential.is_expired(clock.now) is False
    clock.advance(299)
    assert credential.is_expired(clock.now) is False
    clock.advance(2)
    assert credential.is_expired(clock.now) is True
    assert credential.seconds_left(clock.now) == 0.0


def test_revoked_principal_cannot_mint_a_credential():
    issuer = CredentialIssuer()
    principal = principal_for("refund")
    issuer.revoke(principal)
    with pytest.raises(PermissionError):
        issuer.mint(principal, "refund-service")


def test_issuer_inventories_federated_identities():
    issuer = CredentialIssuer()
    issuer.mint(principal_for("supervisor"), "orders-db")
    issuer.mint(principal_for("supervisor"), "crm")
    issuer.mint(principal_for("refund"), "refund-service")
    assert issuer.federated_identities() == (
        "acme.agent.supervisor",
        "acme.agent.supervisor",
        "acme.agent.refund",
    )


def test_audit_record_names_actor_on_behalf_of_and_session():
    log = AuditLog()
    record = log.record(
        actor="acme.agent.refund",
        on_behalf_of="customer-4821",
        session="sess-7f3a",
        tool="issue_refund",
        decision="allow",
    )
    assert "actor=acme.agent.refund" in record.line()
    assert "on_behalf_of=customer-4821" in record.line()
    assert "session=sess-7f3a" in record.line()


def test_audit_log_attributes_each_call_to_a_distinct_actor():
    issuer = CredentialIssuer()
    log = AuditLog()
    for role, tool in (("policy", "search_policy"), ("refund", "refund_order")):
        principal = principal_for(role)
        issuer.mint(principal, "acme")
        log.record(
            actor=principal.agent_id,
            on_behalf_of="customer-4821",
            session="sess-7f3a",
            tool=tool,
            decision="allow",
        )
    actors = [r.actor for r in log.records]
    assert actors == ["acme.agent.policy", "acme.agent.refund"]
    assert len(set(actors)) == 2


def test_token_cache_reuses_a_fresh_credential():
    clock = FakeClock()
    issuer = CredentialIssuer(clock=clock)
    cache = TokenCache(issuer, skew_seconds=30)
    principal = principal_for("order")
    cache.token_for(principal, "orders-db", clock.now)
    cache.token_for(principal, "orders-db", clock.now)
    assert issuer.mints == 1
    assert cache.refreshes == 1
    assert cache.cache_hits == 1


def test_token_cache_serves_cached_credential_on_transient_refresh_failure():
    clock = FakeClock()
    issuer = CredentialIssuer(ttl_seconds=300, clock=clock)
    cache = TokenCache(issuer, skew_seconds=30)
    principal = principal_for("order")
    first = cache.token_for(principal, "orders-db", clock.now)
    # Move inside the skew window so a refresh would be attempted; the refresh
    # fails transiently, so the cache must keep serving the still-valid token.
    clock.advance(280)
    served = cache.token_for(principal, "orders-db", clock.now, refresh_ok=False)
    assert served is first
    assert issuer.mints == 1
    assert cache.cache_hits == 1


def test_run_pattern_emits_a_keyless_short_lived_identity_and_an_audit_actor():
    result = run_pattern(
        agent_role="refund",
        caller="customer-4821",
        session="sess-7f3a",
        tool="refund_order",
        audience="refund-service",
    )
    assert result.steps == [
        "mint_keyless_short_lived_credential",
        "record_audit_actor",
    ]
    assert "actor=acme.agent.refund" in result.output
    assert "keyless=True" in result.output
    assert "on_behalf_of=customer-4821" in result.output
    assert result.audit is not None
    assert result.audit.actor == "acme.agent.refund"


def test_mock_llm_proposes_a_call_but_never_holds_the_identity():
    llm = MockLLM(proposed_tool="refund_order")
    response = llm.complete("you are a refund agent", "refund this order")
    assert response.tool_call == "refund_order"
    # The mock model carries no credential; identity is minted outside the model.
    assert not hasattr(response, "credential")
