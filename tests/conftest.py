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
        self.raw = client
        self._runner = runner

    def run(self, result):
        return self._runner.run(result) if inspect.iscoroutine(result) else result

    def __getattr__(self, name):
        attribute = getattr(self.raw, name)
        if not callable(attribute):
            return attribute
        return lambda *args, **kwargs: self.run(attribute(*args, **kwargs))


class ClientFactory:
    def __init__(self, client_class, runner):
        self.client_class = client_class
        self.runner = runner
        self.drivers = []

    def __call__(self, base_url, token=None, **kwargs):
        return self._track(self.client_class(base_url, token, **kwargs))

    def from_credentials(self, base_url, username, password, **kwargs):
        driver = Driver(None, self.runner)
        client = driver.run(
            self.client_class.from_credentials(base_url, username, password, **kwargs)
        )
        return self._track(client)

    def _track(self, client):
        driver = Driver(client, self.runner)
        self.drivers.append(driver)
        return driver


@pytest.fixture(params=[NetDocClient, NetDocSyncClient], ids=['async', 'sync'])
def client_factory(request):
    with asyncio.Runner() as runner:
        factory = ClientFactory(request.param, runner)
        yield factory
        for driver in factory.drivers:
            driver.close()
