# NetDoc SDK

[![Python Version](https://img.shields.io/badge/python-3.12%20%7C%203.13-blue)](https://www.python.org/downloads/)
[![PyPI version](https://img.shields.io/pypi/v/netdoc-sdk.svg)](https://pypi.org/project/netdoc-sdk/)
[![License](https://img.shields.io/badge/license-GPL--3.0--or--later-green.svg)](https://github.com/NetDocLab/netdoc-sdk/blob/main/LICENSE)

Python SDK for NetDoc's `/api/v1` API, with an asynchronous and a synchronous client.
Endpoint methods and models are generated from the backend `openapi.yaml`.

## Installation

```bash
pip install netdoc-sdk
```

## Quick start

```python
import asyncio

from netdoc_sdk import NetDocClient


async def main():
    async with NetDocClient('https://netdoc.example.com', token='your-api-token') as client:
        page = await client.snapshots_list()
        for snapshot in page.results:
            print(snapshot.id, snapshot.label)


asyncio.run(main())
```

`NetDocSyncClient` has the same methods, without `await`:

```python
from netdoc_sdk import NetDocSyncClient

with NetDocSyncClient('https://netdoc.example.com', token='your-api-token') as client:
    site = client.sites_add(name='Milan')
    client.sites_update(site.id, city='Milano')
    client.sites_delete(site.id)
```

## Method names

Each API operation is a method named `<resource>_<action>`:

| Action | Method | Example |
|---|---|---|
| List | `_list(**filters)` | `devices_list(page_size=100)` |
| Read | `_get(id)` | `devices_get(device_id)` |
| Create | `_add(data, **fields)` | `sites_add(name='Milan')` |
| Update | `_update(id, data, **fields)` | `sites_update(site_id, city='Milano')` |
| Delete | `_delete(id)` | `sites_delete(site_id)` |

The full list is in
[`_generated_endpoints.py`](https://github.com/NetDocLab/netdoc-sdk/blob/main/src/netdoc_sdk/_generated_endpoints.py).

Request bodies can be passed as keyword arguments, as a mapping or as a model from
`netdoc_sdk.models._generated_models`. Keyword arguments and model fields set to `None`
are not sent. A mapping is sent as it is, so use it to send an explicit `null`.

Passwords and secrets in request models are `SecretStr`: they are masked in `repr()`
and `model_dump()`, and sent in clear to the backend. Read them with
`get_secret_value()`. Tokens stay plain strings, hidden from `repr()`.

## Pagination

List methods return **one page** (`count`, `next`, `previous`, `results`). To read
everything, ask for the following pages until `next` is empty:

```python
devices, page = [], 1
while True:
    response = client.devices_list(page=page, page_size=200)
    devices += response.results
    if not response.next:
        break
    page += 1
```

## Authentication

Pass an API token (sent as `Authorization: Token <token>`), or obtain one from a
username and password:

```python
client = NetDocSyncClient.from_credentials('https://netdoc.example.com', 'user', 'password')

# Async client
client = await NetDocClient.from_credentials('https://netdoc.example.com', 'user', 'password')
```

## Client options

| Option | Default | Description |
|---|---|---|
| `token` | `None` | API token |
| `tenant_id` | `None` | Sent as `X-Tenant-ID`, for superusers only |
| `timeout` | `30.0` | Request timeout in seconds |
| `max_retries` | `5` | Retries after a `429` response, honouring `Retry-After` |
| `verify` | `True` | TLS certificate verification; keep it enabled in production |
| `headers` | `None` | Added to every request |
| `transport` | `None` | Passed to the underlying `httpx2` client |

The base URL may be given with or without the `/api/v1` suffix.

Use the client as a context manager, or call `close()` when done.

## Errors

All SDK exceptions inherit from `NetDocError` and expose:

- `status_code`: the HTTP status, `None` for network errors;
- `message`: the `title` sent by the server (`detail` is an alias of it);
- `errors`: the messages by field, such as `{'name': ['This field may not be blank.']}`,
  empty if the error concerns no field;
- `body`: the whole response; on a server error in debug mode it holds the `traceback`.

| Exception | Raised for |
|---|---|
| `ValidationError` | 400, and empty responses; field errors are in `errors` |
| `InvalidResponseError` | a response does not match the model; fields are in `errors` |
| `AuthenticationError` | 401 |
| `PermissionDeniedError` | 403 |
| `NotFoundError` | 404 |
| `MethodNotAllowedError` | 405 |
| `RateLimitError` | 429 after all retries; `retry_after` in seconds |
| `ServerError` | 5xx |
| `ConnectionError` | timeouts and transport failures |
| `NetDocError` | any other unexpected status, such as 409 |

```python
from netdoc_sdk import NetDocError, NotFoundError

try:
    client.sites_get('missing-id')
except NotFoundError as exc:
    print(exc.message)
except NetDocError as exc:
    print(exc.status_code, exc)
```

An identifier that is empty, is `.` or `..`, or contains `/`, `?` or `#` would change
the request URL: it raises `ValueError` and nothing is sent.

A response that does not match the expected model raises
A response which does not match the SDK models raises `InvalidResponseError`: check that SDK and
backend versions match.

## Contributing

See [CONTRIBUTING](https://github.com/NetDocLab/netdoc-sdk/blob/main/CONTRIBUTING.md)
and the
[source code reference](https://github.com/NetDocLab/netdoc-sdk/blob/main/docs/reference/netdoc_sdk.md).

## License

GPL-3.0-or-later, see
[LICENSE](https://github.com/NetDocLab/netdoc-sdk/blob/main/LICENSE).
