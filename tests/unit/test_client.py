"""Client setup: base URL, headers and connection lifecycle."""

import logging

import pytest
import respx2 as respx
from fakes import BASE, TOKEN, page

from netdoc_sdk._client_base import _NetDocClientBase


@pytest.mark.parametrize(
    ('given', 'expected'),
    [
        (BASE, BASE),
        (f'{BASE}/', BASE),
        (f'{BASE}/api/v1', BASE),
        (f'{BASE}/api/v1/', BASE),
        (f'{BASE}/netdoc/api/v1', f'{BASE}/netdoc'),
        ('', 'http://localhost'),
    ],
)
def test_base_url_is_normalised(given, expected):
    """The base URL loses trailing slashes and the API path."""
    assert _NetDocClientBase(base_url=given).base_url == expected


def _sent_headers(client):
    """Return the headers of one request sent by the client."""
    route = respx.get(f'{BASE}/api/v1/sites/').mock(return_value=page())
    client.sites_list()
    return route.calls[0].request.headers


@respx.mock
def test_default_headers(client_factory):
    """Without settings, no token or tenant header is sent."""
    headers = _sent_headers(client_factory(BASE))
    assert headers['accept'] == 'application/json'
    assert 'authorization' not in headers
    assert 'x-tenant-id' not in headers


@respx.mock
def test_configured_headers_are_sent(client_factory):
    """Token, tenant and custom headers reach the request."""
    client = client_factory(BASE, TOKEN, tenant_id='tenant-xyz', headers={'X-Custom': 'value'})
    headers = _sent_headers(client)
    assert headers['authorization'] == f'Token {TOKEN}'
    assert headers['accept'] == 'application/json'
    assert headers['x-tenant-id'] == 'tenant-xyz'
    assert headers['x-custom'] == 'value'


def test_disabling_tls_verification_is_logged(client_factory, caplog):
    """`verify=False` logs a warning."""
    with caplog.at_level(logging.WARNING, logger='netdoc_sdk'):
        client_factory(BASE, verify=False)
    assert 'TLS certificate verification is disabled' in caplog.text


def test_timeout_reaches_httpx(client_factory):
    """The default and custom timeouts are applied."""
    assert client_factory(BASE).client.timeout.read == 30.0
    assert client_factory(BASE, timeout=2.5).client.timeout.connect == 2.5


def test_connection_is_opened_lazily_and_closed(client):
    """The pool exists only between first use and close."""
    assert client.raw._client is None
    _ = client.client
    assert client.raw._client is not None
    client.close()
    assert client.raw._client is None


def test_context_manager_opens_and_closes_the_connection(client):
    """The context manager owns the pool."""
    enter, leave = ('__aenter__', '__aexit__') if _is_async(client) else ('__enter__', '__exit__')
    assert client.run(getattr(client.raw, enter)()) is client.raw
    assert client.raw._client is not None
    client.run(getattr(client.raw, leave)(None, None, None))
    assert client.raw._client is None


def test_context_manager_reuses_an_open_connection(client):
    """Entering does not replace an open pool."""
    opened = client.client
    enter = '__aenter__' if _is_async(client) else '__enter__'
    client.run(getattr(client.raw, enter)())
    assert client.client is opened


def _is_async(client):
    """Tell which kind of client is wrapped."""
    return hasattr(client.raw, '__aenter__')
