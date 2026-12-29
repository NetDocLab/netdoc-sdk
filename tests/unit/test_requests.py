"""What is put on the wire: path, query string, body and authentication."""

import json

import httpx2 as httpx
import pytest
import respx2 as respx
from fakes import BASE, TOKEN, page

from netdoc_sdk._client_base import _NetDocClientBase
from netdoc_sdk.exceptions import AuthenticationError
from netdoc_sdk.models._generated_models import SiteDetailRequest

client_base = _NetDocClientBase(base_url=BASE)


@pytest.mark.parametrize(
    ('path', 'expected'),
    [
        ('sites/', 'api/v1/sites/'),
        ('/sites/', 'api/v1/sites/'),
        ('devices/42/interfaces/', 'api/v1/devices/42/interfaces/'),
        ('sites/99/', 'api/v1/sites/99/'),
    ],
)
def test_api_path(path, expected):
    """Paths are placed under the API prefix."""
    assert client_base._api_path(path) == expected


@pytest.mark.parametrize('identifier', ['', '.', '..', '../tenants/1', 'a?b=1', 'a#b'])
def test_identifier_that_changes_the_path_is_rejected(client, identifier):
    """An identifier must never reach another endpoint; nothing is sent."""
    with respx.mock, pytest.raises(ValueError, match='Invalid identifier'):
        client.sites_delete(identifier)


def test_encoded_identifier_is_not_encoded_again():
    """netdoc-cli percent-encodes identifiers before calling the SDK."""
    assert client_base._path_param('r1%40lab') == 'r1%40lab'


@pytest.mark.parametrize(
    ('params', 'expected'),
    [
        (None, None),
        ({}, None),
        ({'a': None, 'b': None}, None),
        ({'a': 1, 'b': None, 'c': 'x'}, {'a': 1, 'c': 'x'}),
        ({'page': 0}, {'page': 0}),
        ({'active': False}, {'active': False}),
        ({'q': ''}, {'q': ''}),
    ],
)
def test_clean_params(params, expected):
    """Only None values are dropped, not falsy ones."""
    assert client_base._clean_params(params) == expected


@pytest.mark.parametrize(
    ('filters', 'query'),
    [
        ({}, b''),
        ({'name': None}, b''),
        ({'name': 'milan'}, b'name=milan'),
        ({'name': 'milan', 'page': 2}, b'name=milan&page=2'),
    ],
)
@respx.mock
def test_filters_become_the_query_string(client, filters, query):
    """Keyword filters are sent as query parameters."""
    route = respx.get(url__startswith=f'{BASE}/api/v1/sites/').mock(return_value=page())
    client.sites_list(**filters)
    assert route.calls[0].request.url.query == query


@pytest.mark.parametrize(
    ('body', 'fields', 'expected'),
    [
        (None, {}, None),
        ({}, {}, None),
        (None, {'code': None}, None),
        ({'name': 'site-a'}, {}, {'name': 'site-a'}),
        ({'name': 'rome'}, {'code': 'RM'}, {'name': 'rome', 'code': 'RM'}),
        ({'name': 'old'}, {'name': 'new'}, {'name': 'new'}),
        ({'name': 'rome'}, {'code': None}, {'name': 'rome'}),
        # A mapping is sent as it is: it is how to send an explicit null
        ({'site': None}, {}, {'site': None}),
        (SiteDetailRequest(name='rome'), {}, {'name': 'rome'}),
    ],
)
def test_serialize_body(body, fields, expected):
    """Mappings, models and keyword fields are merged into the body."""
    assert client_base._serialize_body(body, **fields) == expected


@respx.mock
def test_body_is_sent_as_json(client):
    """The body is sent with the JSON content type."""
    route = respx.post(f'{BASE}/api/v1/tokens/').mock(
        return_value=httpx.Response(200, json={'token': 'tok'})
    )
    client.tokens_add(username='admin', password='secret')
    request = route.calls[0].request
    assert request.headers['content-type'] == 'application/json'
    assert json.loads(request.content) == {'username': 'admin', 'password': 'secret'}


@respx.mock
def test_from_credentials_returns_a_token_client(client_factory):
    """Logging in gives a client using the new token."""
    route = respx.post(f'{BASE}/api/v1/tokens/').mock(
        return_value=httpx.Response(200, json={'token': 'generated-token-xyz'})
    )
    client = client_factory.from_credentials(f'{BASE}/', 'admin', 'secret')

    assert isinstance(client.raw, client_factory.client_class)
    assert client.token == 'generated-token-xyz'
    assert client.base_url == BASE
    assert json.loads(route.calls[0].request.content) == {
        'username': 'admin',
        'password': 'secret',
    }


@respx.mock
def test_from_credentials_with_invalid_credentials(client_factory):
    """A refused login raises AuthenticationError."""
    respx.post(f'{BASE}/api/v1/tokens/').mock(
        return_value=httpx.Response(401, json={'title': 'Invalid credentials.', 'errors': {}})
    )
    with pytest.raises(AuthenticationError):
        client_factory.from_credentials(BASE, 'wrong', TOKEN)
