"""Asynchronous and synchronous HTTP clients for the NetDoc API."""

from __future__ import annotations

import asyncio
import time
from itertools import count
from typing import TYPE_CHECKING, Any

import httpx2 as httpx

from netdoc_sdk._client_base import _NetDocClientBase
from netdoc_sdk.exceptions import ConnectionError

if TYPE_CHECKING:
    from collections.abc import Iterable, Mapping


class NetDocClient(_NetDocClientBase):
    """Client for asyncio code: endpoint methods must be awaited."""

    _client: httpx.AsyncClient | None = None

    @property
    def client(self) -> httpx.AsyncClient:
        """The async HTTP client, created on first use."""
        if self._client is None:
            self._client = self._make_client()
        return self._client

    def _make_client(self) -> httpx.AsyncClient:
        """Build the async HTTP client from the settings."""
        return httpx.AsyncClient(
            base_url=self.base_url,
            headers=self._build_headers(),
            timeout=self.timeout,
            transport=self.transport,
            verify=self.verify,
        )

    async def close(self) -> None:
        """Close the underlying HTTP connection pool."""
        if self._client is not None:
            await self._client.aclose()
            self._client = None

    async def __aenter__(self) -> NetDocClient:
        """Open the connection pool."""
        _ = self.client  # reuse the connection pool if it is already open
        return self

    async def __aexit__(self, exc_type: Any, exc_val: Any, exc_tb: Any) -> None:
        """Close the connection pool."""
        await self.close()

    @classmethod
    async def from_credentials(
        cls,
        base_url: str,
        username: str,
        password: str,
        **kwargs: Any,
    ) -> NetDocClient:
        """Authenticate with username/password and return a token-authenticated client."""
        async with cls(base_url=base_url, **kwargs) as bootstrap:
            token = await bootstrap.tokens_add(username=username, password=password)  # type: ignore[misc] # tokens_add is shared between sync and async clients
        return cls(base_url=base_url, token=token.token, **kwargs)

    async def _request(
        self,
        method: str,
        path: str,
        *,
        expected_status: int | Iterable[int],
        headers: Mapping[str, str] | None = None,
        json: Any | None = None,
        params: Mapping[str, Any] | None = None,
        response_model: Any = None,
    ) -> Any:
        """Send a request, retrying when rate limited, and parse the response."""
        request_headers = self._request_headers(method, headers)
        expected = self._expected_set(expected_status)

        for attempt in count():
            try:
                response = await self.client.request(
                    method=method,
                    url=self._api_path(path),
                    headers=request_headers,
                    json=json,
                    params=self._clean_params(params),
                )
            except httpx.TimeoutException as exc:
                raise ConnectionError(f'Request timed out: {exc}') from exc
            except httpx.RequestError as exc:
                raise ConnectionError(f'Failed to connect: {exc}') from exc

            if response.status_code in expected:
                return self._parse_response(response, response_model, expected)

            await asyncio.sleep(self._retry_wait(response, attempt))


class NetDocSyncClient(_NetDocClientBase):
    """Client for blocking code: endpoint methods return values directly."""

    _client: httpx.Client | None = None

    @property
    def client(self) -> httpx.Client:
        """The sync HTTP client, created on first use."""
        if self._client is None:
            self._client = self._make_client()
        return self._client

    def _make_client(self) -> httpx.Client:
        """Build the sync HTTP client from the settings."""
        return httpx.Client(
            base_url=self.base_url,
            headers=self._build_headers(),
            timeout=self.timeout,
            transport=self.transport,
            verify=self.verify,
        )

    def close(self) -> None:
        """Close the underlying HTTP connection pool."""
        if self._client is not None:
            self._client.close()
            self._client = None

    def __enter__(self) -> NetDocSyncClient:
        """Open the connection pool."""
        _ = self.client  # reuse the connection pool if it is already open
        return self

    def __exit__(self, exc_type: Any, exc_val: Any, exc_tb: Any) -> None:
        """Close the connection pool."""
        self.close()

    @classmethod
    def from_credentials(
        cls,
        base_url: str,
        username: str,
        password: str,
        **kwargs: Any,
    ) -> NetDocSyncClient:
        """Authenticate with username/password and return a token-authenticated client."""
        with cls(base_url=base_url, **kwargs) as bootstrap:
            token = bootstrap.tokens_add(username=username, password=password)
        return cls(base_url=base_url, token=token.token, **kwargs)

    def _request(
        self,
        method: str,
        path: str,
        *,
        expected_status: int | Iterable[int],
        headers: Mapping[str, str] | None = None,
        json: Any | None = None,
        params: Mapping[str, Any] | None = None,
        response_model: Any = None,
    ) -> Any:
        """Send a request, retrying when rate limited, and parse the response."""
        request_headers = self._request_headers(method, headers)
        expected = self._expected_set(expected_status)

        for attempt in count():
            try:
                response = self.client.request(
                    method=method,
                    url=self._api_path(path),
                    headers=request_headers,
                    json=json,
                    params=self._clean_params(params),
                )
            except httpx.TimeoutException as exc:
                raise ConnectionError(f'Request timed out: {exc}') from exc
            except httpx.RequestError as exc:
                raise ConnectionError(f'Failed to connect: {exc}') from exc

            if response.status_code in expected:
                return self._parse_response(response, response_model, expected)

            time.sleep(self._retry_wait(response, attempt))
