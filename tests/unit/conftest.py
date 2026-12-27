"""Unit tests check the skeleton of the SDK: no backend and no network."""

import pytest
from fakes import BASE, TOKEN


@pytest.fixture
def client(client_factory):
    """A client with a token, against the fake backend."""
    return client_factory(BASE, TOKEN)
