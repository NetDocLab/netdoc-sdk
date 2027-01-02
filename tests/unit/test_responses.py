"""Responses and transport failures: parsing, exceptions and retries."""

import httpx2 as httpx
import pytest
import respx2 as respx
from fakes import BASE, TOKEN, page

from netdoc_sdk import exceptions as errors
from netdoc_sdk.models._generated_models import PaginatedSiteListList, SiteDetail

SITES = f'{BASE}/api/v1/sites/'
SITE = {
    'id': 'site-1',
    'is_default': True,
    'name': 'milan',
    'site_type': 'branch',
    'address': '',
    'city': '',
    'region': '',
    'country': '',
    'matching_rule': '',
    'sibling_order': 0,
    'created_at': '2026-05-23 06:37:34.246550Z',
    'updated_at': '2026-05-23 06:37:34.246550Z',
}


@pytest.fixture
def client(client_factory):
    """A client that does not retry."""
    return client_factory(BASE, TOKEN, max_retries=0)


@pytest.mark.parametrize(
    ('status', 'error'),
    [
        (400, errors.ValidationError),
        (401, errors.AuthenticationError),
        (403, errors.PermissionDeniedError),
        (404, errors.NotFoundError),
        (405, errors.MethodNotAllowedError),
        (429, errors.RateLimitError),
        (500, errors.ServerError),
        (503, errors.ServerError),
        (409, errors.NetDocError),
    ],
)
@respx.mock
def test_status_is_mapped_to_an_exception(client, status, error):
    """Each error status raises its own exception."""
    body = {'title': 'Something went wrong.', 'errors': {}}
    respx.get(SITES).mock(return_value=httpx.Response(status, json=body))
    with pytest.raises(error) as exc:
        client.sites_list()
    assert type(exc.value) is error
    assert exc.value.status_code == status
    assert exc.value.body == body
    assert exc.value.message == 'Something went wrong.'
    assert exc.value.errors == {}
    if error is not errors.RateLimitError:
        assert 'Something went wrong.' in str(exc.value)


@respx.mock
def test_field_errors_are_exposed(client):
    """A 400 exposes the title and the messages by field."""
    errors_by_field = {'name': ['This field is required.']}
    body = {'title': 'Invalid input.', 'errors': errors_by_field}
    respx.get(SITES).mock(return_value=httpx.Response(400, json=body))
    with pytest.raises(errors.ValidationError) as exc:
        client.sites_list()
    assert exc.value.message == 'Invalid input.'
    assert exc.value.errors == errors_by_field
    assert 'This field is required.' in str(exc.value)


@respx.mock
def test_error_with_a_non_json_body(client):
    """A plain text error body becomes the message."""
    respx.get(SITES).mock(return_value=httpx.Response(503, content=b'Service Unavailable'))
    with pytest.raises(errors.ServerError) as exc:
        client.sites_list()
    assert exc.value.message == 'Service Unavailable'


@pytest.mark.parametrize(('headers', 'retry_after'), [({'Retry-After': '60'}, 60), ({}, None)])
@respx.mock
def test_rate_limit_retry_after(client, headers, retry_after):
    """`retry_after` comes from the header, when present."""
    respx.get(SITES).mock(return_value=httpx.Response(429, headers=headers))
    with pytest.raises(errors.RateLimitError) as exc:
        client.sites_list()
    assert exc.value.retry_after == retry_after


@respx.mock
def test_rate_limited_request_is_retried(client_factory):
    """A 429 is retried until it succeeds."""
    route = respx.get(SITES).mock(
        side_effect=[httpx.Response(429, headers={'Retry-After': '0'}), page()]
    )
    assert client_factory(BASE, max_retries=1).sites_list().count == 0
    assert route.call_count == 2


@respx.mock
def test_retries_are_bounded(client_factory):
    """A negative Retry-After must not break the wait."""
    route = respx.get(SITES).mock(return_value=httpx.Response(429, headers={'Retry-After': '-1'}))
    with pytest.raises(errors.RateLimitError):
        client_factory(BASE, max_retries=1).sites_list()
    assert route.call_count == 2


@pytest.mark.parametrize(
    'failure',
    [
        httpx.ConnectError,
        httpx.ConnectTimeout,
        httpx.ReadTimeout,
        httpx.RemoteProtocolError,
        httpx.DecodingError,
    ],
)
@respx.mock
def test_transport_failure_raises_sdk_connection_error(client, failure):
    """httpx failures are wrapped by the SDK."""
    respx.get(SITES).mock(side_effect=failure('failure'))
    with pytest.raises(errors.ConnectionError):
        client.sites_list()


@respx.mock
def test_list_response_is_parsed(client):
    """A list response becomes a paginated model."""
    respx.get(SITES).mock(return_value=page(SITE))
    result = client.sites_list()
    assert isinstance(result, PaginatedSiteListList)
    assert result.count == 1
    assert result.results[0].name == 'milan'


@respx.mock
def test_detail_response_is_parsed(client):
    """A detail response becomes its model."""
    respx.get(f'{SITES}site-1/').mock(return_value=httpx.Response(200, json=SITE))
    result = client.sites_get('site-1')
    assert isinstance(result, SiteDetail)
    assert (result.id, result.name) == ('site-1', 'milan')


@respx.mock
def test_no_content_returns_none(client):
    """A 204 gives no result."""
    respx.delete(f'{SITES}1/').mock(return_value=httpx.Response(204))
    assert client.sites_delete('1') is None


@respx.mock
def test_optional_response_returns_none(client):
    """An endpoint declaring both 200 and 204 may return no body."""
    respx.get(f'{BASE}/api/v1/snapshots/latest/').mock(return_value=httpx.Response(204))
    assert client.snapshots_latest() is None


@pytest.mark.parametrize(
    ('method', 'path'), [('sites_list', 'sites/'), ('snapshots_latest', 'snapshots/latest/')]
)
@respx.mock
def test_missing_body_raises_validation_error(client, method, path):
    """An empty 200 is an error when a body is expected."""
    respx.get(f'{BASE}/api/v1/{path}').mock(return_value=httpx.Response(200))
    with pytest.raises(errors.ValidationError):
        getattr(client, method)()


@respx.mock
def test_unexpected_response_names_the_fields_without_their_values(client):
    """A response which does not match the model says what is wrong, and no value of it."""
    respx.get(SITES).mock(return_value=httpx.Response(200, json={'count': 'secret-value'}))
    with pytest.raises(errors.InvalidResponseError) as exc:
        client.sites_list()
    assert 'GET /api/v1/sites/' in str(exc.value)
    assert 'count' in exc.value.errors and 'results' in exc.value.errors
    assert 'secret-value' not in str(exc.value)
    assert exc.value.__suppress_context__
