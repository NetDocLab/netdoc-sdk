"""Secrets are masked locally, and still sent in clear to the backend."""

from netdoc_sdk._client_base import _NetDocClientBase
from netdoc_sdk.models._generated_models import (
    AuthToken,
    AuthTokenRequest,
    DiscoveryJobClaim,
    PatchedCredentialDetailRequest,
)


def test_request_secrets_are_masked():
    request = PatchedCredentialDetailRequest(password='hunter2', secret='enable-me')
    dumps = f'{request!r} {request} {request.model_dump()} {request.model_dump_json()}'
    assert 'hunter2' not in dumps
    assert 'enable-me' not in dumps


def test_request_secrets_are_sent_in_clear():
    request = AuthTokenRequest(username='admin', password='hunter2')
    assert _NetDocClientBase._serialize_body(request) == {
        'username': 'admin',
        'password': 'hunter2',
    }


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
