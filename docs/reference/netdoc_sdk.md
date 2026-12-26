# Source Code Reference

## Layout

```text
src/netdoc_sdk/
├── __init__.py               # Public exports
├── _client_base.py           # Headers, paths, error mapping, response parsing
├── client.py                 # NetDocClient and NetDocSyncClient: transport and retries
├── exceptions.py             # Exception hierarchy
├── _generated_endpoints.py   # One method per API operation (generated)
└── models/
    ├── core.py               # APIModel base class
    └── _generated_models.py  # Request and response models (generated)
```

## Request flow

1. An endpoint method, such as `sites_list()`, calls `self._request(...)`.
2. Each client implements `_request`: the async one returns a coroutine, the sync
   one the result. This is why the endpoint methods are shared.
3. `_request` sends the call and retries `429` responses up to `max_retries` times.
4. Transport failures become `ConnectionError`, unexpected statuses become the
   matching exception, and successful bodies are validated into the response model.

## Generated files

`update_data.py` reads `../netdoc/docs/api/openapi.yaml` and writes the models and
endpoint methods. Do not edit those two files: change the generator or the backend
schema, then run it again.

`netdoc-cli` reads `_generated_endpoints.py` to bind its commands: it relies on the
positional HTTP method and path passed to `_request`, and on the `params` and
`response_model` names.
