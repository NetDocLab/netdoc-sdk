"""Exceptions raised by the clients, all derived from `NetDocError`."""

from typing import Any


class NetDocError(Exception):
    """Base class of all SDK errors.

    Attributes:
        message (str): Human-readable error message, the ``title`` sent by the server
        status_code (int | None): HTTP status code, None for network errors
        errors (dict[str, list[str]]): Messages by field, empty if no field is concerned
        body (Any): Parsed response body
    """

    def __init__(
        self,
        message: str,
        status_code: int | None = None,
        *,
        errors: dict[str, list[str]] | None = None,
        body: Any = None,
    ):
        """Store the message and what the server answered."""
        super().__init__(message)
        self.message = message
        self.status_code = status_code
        self.errors = errors or {}
        self.body = body

    def __str__(self) -> str:
        """Append the field errors to the message."""
        if self.errors:
            return f'{self.message}: {self.errors}'
        return self.message


class AuthenticationError(NetDocError):
    """The token or the credentials are missing or invalid (401)."""

    def __init__(
        self,
        message: str = 'Authentication failed',
        *,
        errors: dict[str, list[str]] | None = None,
        body: Any = None,
    ):
        """Set the status code and message of the error."""
        super().__init__(message, status_code=401, errors=errors, body=body)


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
        errors: dict[str, list[str]] | None = None,
        body: Any = None,
    ):
        """Set the status code and message of the error."""
        super().__init__(message, status_code=405, errors=errors, body=body)


class NotFoundError(NetDocError):
    """The resource does not exist (404)."""

    def __init__(
        self,
        message: str = 'Resource not found',
        *,
        errors: dict[str, list[str]] | None = None,
        body: Any = None,
    ):
        """Set the status code and message of the error."""
        super().__init__(message, status_code=404, errors=errors, body=body)


class PermissionDeniedError(NetDocError):
    """The role or the tenant of the user does not allow this (403)."""

    def __init__(
        self,
        message: str = 'Permission denied',
        *,
        errors: dict[str, list[str]] | None = None,
        body: Any = None,
    ):
        """Set the status code and message of the error."""
        super().__init__(message, status_code=403, errors=errors, body=body)


class RateLimitError(NetDocError):
    """Too many requests (429).

    Attributes:
        retry_after (int | None): Seconds to wait, if the server said so
    """

    def __init__(
        self,
        retry_after: int | None = None,
        *,
        message: str = 'Rate limit exceeded',
        errors: dict[str, list[str]] | None = None,
        body: Any = None,
    ):
        """Set the status code and message of the error."""
        super().__init__(message, status_code=429, errors=errors, body=body)
        self.retry_after = retry_after


class ServerError(NetDocError):
    """The server failed (5xx); `status_code` tells which error."""

    def __init__(
        self,
        message: str = 'NetDoc API server error',
        status_code: int = 500,
        *,
        errors: dict[str, list[str]] | None = None,
        body: Any = None,
    ):
        """Set the status code and message of the error."""
        super().__init__(message, status_code=status_code, errors=errors, body=body)


class InvalidResponseError(NetDocError):
    """A successful response does not match the model: SDK and backend versions differ."""


class ValidationError(NetDocError):
    """The request data was refused (400)."""

    def __init__(
        self,
        message: str,
        *,
        errors: dict[str, list[str]] | None = None,
        body: Any = None,
    ):
        """Set the status code and message of the error."""
        super().__init__(message, status_code=400, errors=errors, body=body)
