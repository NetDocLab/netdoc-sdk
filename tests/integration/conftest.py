"""Fixtures for the integration tests: a live NetDoc backend and a real database.

Each client fixture creates a user with the given role and returns a client
authenticated as that user. Roles other than superuser belong to a test tenant.
"""

import pytest
from apps.core.models import Tenant
from asgiref.sync import sync_to_async
from django.contrib.auth import get_user_model
from rest_framework.authtoken.models import Token

from netdoc_sdk.client import NetDocClient, NetDocSyncClient

# Throwaway credentials, only valid in the temporary test database
PASSWORD = '986629a7ca89202a3ef2ae1dd9d5fb37'


def _create_user(role: str):
    """Create a user: `superuser`, or a member of a new test tenant with `role`."""
    attributes = {'is_superuser': True}
    if role != 'superuser':
        tenant = Tenant.objects.create(name='conftest-tenant')
        attributes = {'tenant': tenant, 'role': role, 'email': f'{role}@example.com'}
    return get_user_model().objects.create_user(
        username=f'conftest-{role}', password=PASSWORD, **attributes
    )


def _token_client(client_class, live_server, role: str):
    token, _ = Token.objects.get_or_create(user=_create_user(role))
    return client_class(base_url=live_server.url, token=token.key)


@pytest.fixture
def superuser_client(db, live_server):
    return _token_client(NetDocClient, live_server, 'superuser')


@pytest.fixture
def superuser_sync_client(db, live_server):
    return _token_client(NetDocSyncClient, live_server, 'superuser')


@pytest.fixture
def admin_client(db, live_server):
    return _token_client(NetDocClient, live_server, 'admin')


@pytest.fixture
def admin_sync_client(db, live_server):
    return _token_client(NetDocSyncClient, live_server, 'admin')


@pytest.fixture
def collector_client(db, live_server):
    return _token_client(NetDocClient, live_server, 'collector')


@pytest.fixture
def collector_sync_client(db, live_server):
    return _token_client(NetDocSyncClient, live_server, 'collector')


@pytest.fixture
async def admin_client_by_password(db, live_server):
    """Async admin client authenticated through `from_credentials()`."""
    user = await sync_to_async(_create_user)('admin')
    client = await NetDocClient.from_credentials(live_server.url, user.username, PASSWORD)
    async with client:
        yield client


@pytest.fixture
def admin_sync_client_by_password(db, live_server):
    """Sync admin client authenticated through `from_credentials()`."""
    user = _create_user('admin')
    with NetDocSyncClient.from_credentials(live_server.url, user.username, PASSWORD) as client:
        yield client
