"""Run the same test against both clients.

``client_factory`` builds clients of one kind, then of the other. Coroutines
returned by the async client are run to completion, so tests are plain functions
and can use the Django ORM directly.
"""

import asyncio
import inspect

import pytest

from netdoc_sdk.client import NetDocClient, NetDocSyncClient


class Driver:
    """A client of either kind, used as a synchronous one."""

    def __init__(self, client, runner):
        """Wrap a client and the runner for its coroutines."""
        self.raw = client
        self._runner = runner

    def run(self, result):
        """Return the result, running it first if it is a coroutine."""
        return self._runner.run(result) if inspect.iscoroutine(result) else result

    def __getattr__(self, name):
        """Forward to the client, running any coroutine returned."""
        attribute = getattr(self.raw, name)
        if not callable(attribute):
            return attribute
        return lambda *args, **kwargs: self.run(attribute(*args, **kwargs))


class ClientFactory:
    """Build clients of one kind and remember them for closing."""

    def __init__(self, client_class, runner):
        """Store the client class and the runner."""
        self.client_class = client_class
        self.runner = runner
        self.drivers = []

    def __call__(self, base_url, token=None, **kwargs):
        """Build a client, with an optional token."""
        return self._track(self.client_class(base_url, token, **kwargs))

    def from_credentials(self, base_url, username, password, **kwargs):
        """Build a client by logging in with username and password."""
        driver = Driver(None, self.runner)
        client = driver.run(
            self.client_class.from_credentials(base_url, username, password, **kwargs)
        )
        return self._track(client)

    def _track(self, client):
        """Wrap the client and keep it for closing."""
        driver = Driver(client, self.runner)
        self.drivers.append(driver)
        return driver


@pytest.fixture(params=[NetDocClient, NetDocSyncClient], ids=['async', 'sync'])
def client_factory(request):
    """Provide a factory for the async client, then for the sync one."""
    with asyncio.Runner() as runner:
        factory = ClientFactory(request.param, runner)
        yield factory
        for driver in factory.drivers:
            driver.close()
