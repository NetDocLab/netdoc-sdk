"""Client library for the NetDoc `/api/v1` API, asynchronous and synchronous.

Quick start:
    async with NetDocClient(base_url='https://netdoc.example.com', token='...') as client:
        page = await client.snapshots_list()

Models are in `netdoc_sdk.models._generated_models`.
"""

from netdoc_sdk.client import NetDocClient, NetDocSyncClient
from netdoc_sdk.exceptions import (
    AuthenticationError,
    ConnectionError,
    InvalidResponseError,
    MethodNotAllowedError,
    NetDocError,
    NotFoundError,
    PermissionDeniedError,
    RateLimitError,
    ServerError,
    ValidationError,
)

__all__ = [
    'AuthenticationError',
    'ConnectionError',
    'InvalidResponseError',
    'MethodNotAllowedError',
    'NetDocClient',
    'NetDocError',
    'NetDocSyncClient',
    'NotFoundError',
    'PermissionDeniedError',
    'RateLimitError',
    'ServerError',
    'ValidationError',
]
