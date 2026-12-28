"""Exceptions raised by the clients, all derived from `NetDocError`."""

from typing import Any


class NetDocError(Exception):
    """Base class of all SDK errors.

    Attributes:
        message (str): Human-readable error message
        status_code (int | None): HTTP status code, None for network errors
        detail (Any): Error detail sent by the server
        body (Any): Parsed response body
    """

    def __init__(
        self,
        message: str,
        status_code: int | None = None,
        *,
        detail: Any = None,
        body: Any = None,
    ):
        """Store the message and what the server answered."""
        super().__init__(message)
        self.message = message
        self.status_code = status_code
        self.detail = detail
        self.body = body


class AuthenticationError(NetDocError):
    """The token or the credentials are missing or invalid (401)."""

    def __init__(
        self,
        message: str = 'Authentication failed',
        *,
        detail: Any = None,
        body: Any = None,
    ):
        """Set the status code and message of the error."""
        super().__init__(message, status_code=401, detail=detail, body=body)


class ConnectionError(NetDocError):
    """The server could not be reached, or did not answer properly."""

    def __init__(self, message: str = 'Failed to connect to NetDoc API'):
        """Set the message; there is no status code."""
        super().__init__(message)


class MethodNotAllowedError(NetDocError):
    """The endpoint does not support the HTTP method (405)."""

    def __init__(
        self,
        message: str = 'Method not allowed',
        *,
        detail: Any = None,
        body: Any = None,
    ):
        """Set the status code and message of the error."""
        super().__init__(message, status_code=405, detail=detail, body=body)


class NotFoundError(NetDocError):
    """The resource does not exist (404)."""

    def __init__(
        self,
        message: str = 'Resource not found',
        *,
        detail: Any = None,
        body: Any = None,
    ):
        """Set the status code and message of the error."""
        super().__init__(message, status_code=404, detail=detail, body=body)


class PermissionDeniedError(NetDocError):
    """The role or the tenant of the user does not allow this (403)."""

    def __init__(
        self,
        message: str = 'Permission denied',
        *,
        detail: Any = None,
        body: Any = None,
    ):
        """Set the status code and message of the error."""
        super().__init__(message, status_code=403, detail=detail, body=body)


class RateLimitError(NetDocError):
    """Too many requests (429).

    Attributes:
        retry_after (int | None): Seconds to wait, if the server said so
    """

    def __init__(self, retry_after: int | None = None, *, detail: Any = None, body: Any = None):
        """Set the status code and message of the error."""
        super().__init__('Rate limit exceeded', status_code=429, detail=detail, body=body)
        self.retry_after = retry_after


class ServerError(NetDocError):
    """The server failed (5xx); `status_code` tells which error."""

    def __init__(
        self,
        message: str = 'NetDoc API server error',
        status_code: int = 500,
        *,
        detail: Any = None,
        body: Any = None,
    ):
        """Set the status code and message of the error."""
        super().__init__(message, status_code=status_code, detail=detail, body=body)


class ValidationError(NetDocError):
    """The request data was refused (400).

    `errors` is the response body; the backend nests the field errors under its 'detail'
    key, for example `{"detail": {"name": ["This field may not be blank."]}}`.
    """

    def __init__(self, message: str, errors: Any = None, *, detail: Any = None, body: Any = None):
        """Set the status code and message of the error."""
        super().__init__(message, status_code=400, detail=detail, body=body)
        self.errors = errors if errors is not None else body

    def __str__(self) -> str:
        """Append the field errors to the message."""
        if self.errors:
            return f'{self.message}: {self.errors}'
        return self.message
