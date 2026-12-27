"""Shared base implementation for the sync and async NetDoc clients.

All endpoint methods are defined here as plain ``def`` calls that delegate to
``self._request(...)``. This keeps the public API consistent whether the
underlying transport is synchronous or asynchronous.

Subclasses must implement:
    - ``_request`` (sync or async)
    - ``_make_client`` (returns ``httpx.Client`` or ``httpx.AsyncClient``)
    - the context manager protocol (``__enter__``/``__exit__`` or async equivalents)
    - ``from_credentials`` as a classmethod
"""

import logging
from collections.abc import Iterable, Mapping
from typing import Any, NoReturn

import httpx2 as httpx
from pydantic import BaseModel, TypeAdapter

from netdoc_sdk._generated_endpoints import JsonMapping, _GeneratedEndpoints
from netdoc_sdk.exceptions import (
    AuthenticationError,
    MethodNotAllowedError,
    NetDocError,
    NotFoundError,
    PermissionDeniedError,
    RateLimitError,
    ServerError,
    ValidationError,
)
from netdoc_sdk.models.core import SEND_CONTEXT

logger = logging.getLogger('netdoc_sdk')


class _NetDocClientBase(_GeneratedEndpoints):
    """Shared logic for both the sync and async NetDoc clients."""

    api_prefix = 'api/v1'

    def __init__(
        self,
        base_url: str,
        token: str | None = None,
        *,
        headers: Mapping[str, str] | None = None,
        tenant_id: str | None = None,
        max_retries: int = 5,
        timeout: float = 30.0,
        transport: Any | None = None,
        verify: bool = True,
    ) -> None:
        self.base_url = self._normalize_base_url(base_url)
        self.extra_headers = dict(headers or {})
        self.tenant_id = tenant_id
        self.max_retries = max_retries
        self.timeout = timeout
        self.token = token
        self.transport = transport
        self.verify = verify

        if self.verify is False:
            logger.warning('TLS certificate verification is disabled for %s', self.base_url)

    # ------------------------------------------------------------------
    # Helpers — pure logic, no I/O
    # ------------------------------------------------------------------

    @staticmethod
    def _normalize_base_url(base_url: str) -> str:
        url = httpx.URL(base_url.rstrip('/') or 'http://localhost')
        path = url.path.rstrip('/')
        if path.endswith('/api/v1'):
            path = path[: -len('/api/v1')]
        return str(url.copy_with(path=(path or '/'))).rstrip('/')

    def _build_headers(self) -> dict[str, str]:
        """Assemble the default headers for a new HTTP client instance."""
        headers: dict[str, str] = {'Accept': 'application/json'}
        if self.token:
            headers['Authorization'] = f'Token {self.token}'
        if self.tenant_id:
            headers['X-Tenant-ID'] = self.tenant_id
        headers.update(self.extra_headers)
        return headers

    def _api_path(self, path: str) -> str:
        path = path.lstrip('/')
        if path.startswith(f'{self.api_prefix}/'):
            return path
        return f'{self.api_prefix}/{path}'

    @staticmethod
    def _path_param(value: str) -> str:
        """Reject an identifier that would change the URL path and reach another endpoint."""
        if str(value) in ('', '.', '..') or any(char in str(value) for char in '/?#'):
            raise ValueError(f'Invalid identifier: {value!r}')
        return value

    @staticmethod
    def _clean_params(params: Mapping[str, Any] | None) -> dict[str, Any] | None:
        if not params:
            return None
        cleaned = {k: v for k, v in params.items() if v is not None}
        return cleaned or None

    @staticmethod
    def _serialize_body(body: JsonMapping | None = None, **fields: Any) -> dict[str, Any] | None:
        merged: dict[str, Any] = {}
        if body is not None:
            if isinstance(body, BaseModel):
                merged.update(
                    body.model_dump(
                        mode='json', context=SEND_CONTEXT, exclude_unset=True, exclude_none=True
                    )
                )
            else:
                merged.update(dict(body))
        merged.update({k: v for k, v in fields.items() if v is not None})
        return merged or None

    @staticmethod
    def _request_headers(method: str, extra: Mapping[str, str] | None) -> dict[str, str]:
        """Build per-request headers (Content-Type + any caller overrides)."""
        headers: dict[str, str] = {}
        if method.upper() in ('POST', 'PUT', 'PATCH'):
            headers['Content-Type'] = 'application/json'
        if extra:
            headers.update(extra)
        return headers

    @staticmethod
    def _expected_set(
        expected_status: int | Iterable[int],
    ) -> set[int]:
        if isinstance(expected_status, int):
            return {expected_status}
        return set(expected_status)

    def _parse_retry_after(self, value: str | None) -> float:
        """Return the number of seconds to wait before retrying a 429 response."""
        default = 1.0
        if not value:
            logger.warning('Retry-After header missing; using %.1fs', default)
            return default
        try:
            return max(float(value), 0.0)
        except ValueError:
            logger.warning('Retry-After value %r is invalid; using %.1fs', value, default)
            return default

    def _retry_wait(self, response: httpx.Response, attempt: int) -> float:
        """Return the wait before retrying a rate-limited request, or raise the error."""
        if response.status_code != 429 or attempt >= self.max_retries:
            self._raise_for_error(response)

        wait = self._parse_retry_after(response.headers.get('Retry-After'))
        logger.warning(
            'Rate limited (attempt %d/%d), retrying in %.1fs',
            attempt + 1,
            self.max_retries,
            wait,
        )
        return wait

    def _raise_for_error(self, response: httpx.Response) -> NoReturn:
        """Translate a non-successful HTTP response into an SDK exception."""
        body: Any
        try:
            body = response.json()
        except ValueError:
            body = {'detail': response.text}

        detail = body.get('detail') if isinstance(body, dict) else body
        message = detail if isinstance(detail, str) else f'API error: {response.status_code}'

        if response.status_code == 400:
            raise ValidationError(message, errors=body, detail=detail, body=body)
        if response.status_code == 401:
            raise AuthenticationError(message, detail=detail, body=body)
        if response.status_code == 403:
            raise PermissionDeniedError(message, detail=detail, body=body)
        if response.status_code == 404:
            raise NotFoundError(message, detail=detail, body=body)
        if response.status_code == 405:
            raise MethodNotAllowedError(message, detail=detail, body=body)
        if response.status_code == 429:
            retry_after = response.headers.get('Retry-After')
            raise RateLimitError(
                retry_after=(int(retry_after) if retry_after and retry_after.isdigit() else None),
                detail=detail,
                body=body,
            )
        if response.status_code >= 500:
            raise ServerError(message, status_code=response.status_code, detail=detail, body=body)
        raise NetDocError(message, status_code=response.status_code, detail=detail, body=body)

    def _parse_response(
        self,
        response: httpx.Response,
        response_model: Any,
        expected: set[int],
    ) -> Any:
        """Deserialize a successful response into the expected model.

        This logic is shared by both sync and async implementations so that the
        same validation and edge-case handling is applied consistently.
        """
        if not response_model and not response.content:
            return None

        if response.status_code == 204 and len(expected) > 1:
            # Endpoint may legitimately return 204 with no body.
            return None

        if response_model and not response.content:
            req = response.request
            raise ValidationError(
                f'Expected {response_model} but got nothing',
                errors='',
                detail=f'{req.method} {req.url}',
                body='',
            )

        return TypeAdapter(response_model).validate_python(response.json())
