"""Unit tests check the skeleton of the SDK: no backend and no network."""

import pytest
from fakes import BASE, TOKEN


@pytest.fixture
def client(client_factory):
    return client_factory(BASE, TOKEN)
