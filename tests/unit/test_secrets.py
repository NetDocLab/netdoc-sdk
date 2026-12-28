"""Secrets are masked locally, and still sent in clear to the backend."""

import pydantic
import pytest

from netdoc_sdk._client_base import _NetDocClientBase
from netdoc_sdk.models._generated_models import (
    AuthToken,
    AuthTokenRequest,
    DiscoveryJobClaim,
    PatchedCredentialDetailRequest,
)


def _claim(**fields):
    """Build a job claim carrying passwords."""
    values = {
        'id': '1',
        'run': '2',
        'claim_token': 'def456',
        'inventory': {'all': {'vars': {'ansible_password': 'inventory-pw'}}},
        'credentials': [{'password': 'credential-pw'}],
        'network_ranges': [],
        'known_ip_addresses': [],
        'idempotency_key': 'key',
    }
    return DiscoveryJobClaim(**(values | fields))


def test_request_secrets_are_masked():
    """Passwords do not show in repr or dumps."""
    request = PatchedCredentialDetailRequest(password='hunter2', secret='enable-me')
    dumps = f'{request!r} {request} {request.model_dump()} {request.model_dump_json()}'
    assert 'hunter2' not in dumps
    assert 'enable-me' not in dumps


def test_request_secrets_are_sent_in_clear():
    """The backend receives the real password."""
    request = AuthTokenRequest(username='admin', password='hunter2')
    assert _NetDocClientBase._serialize_body(request) == {
        'username': 'admin',
        'password': 'hunter2',
    }


def test_tokens_are_readable_but_not_in_repr():
    """Tokens are plain attributes hidden from repr."""
    token = AuthToken(token='abc123')
    claim = _claim()
    assert (token.token, claim.claim_token) == ('abc123', 'def456')
    assert 'abc123' not in repr(token) + str(token)
    assert 'def456' not in repr(claim) + str(claim)


def test_claimed_credentials_are_readable_but_not_in_repr():
    """Device passwords are hidden from repr."""
    claim = _claim()
    assert claim.credentials == [{'password': 'credential-pw'}]
    assert claim.inventory['all']['vars']['ansible_password'] == 'inventory-pw'
    assert 'credential-pw' not in repr(claim) + str(claim)
    assert 'inventory-pw' not in repr(claim) + str(claim)


def test_validation_errors_do_not_quote_the_input():
    """Error messages name the field, not its value."""
    with pytest.raises(pydantic.ValidationError) as exc:
        _claim(credentials='leaked-pw')
    assert 'leaked-pw' not in str(exc.value)
    assert 'credentials' in str(exc.value)
