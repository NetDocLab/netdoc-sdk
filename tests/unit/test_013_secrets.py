"""Tokens stay readable, but repr() does not show them."""

from netdoc_sdk.models._generated_models import AuthToken, DiscoveryJobClaim


def test_tokens_are_readable_but_not_in_repr():
    token = AuthToken(token='abc123')
    claim = DiscoveryJobClaim(
        id='1',
        run='2',
        claim_token='def456',
        inventory={},
        credentials=[],
        network_ranges=[],
        known_ip_addresses=[],
        idempotency_key='key',
    )
    assert (token.token, claim.claim_token) == ('abc123', 'def456')
    assert 'abc123' not in repr(token) + str(token)
    assert 'def456' not in repr(claim) + str(claim)
