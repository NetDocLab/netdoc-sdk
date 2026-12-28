"""Fixtures for the integration tests: a live NetDoc backend and a real database.

Every test runs once with each client. Users are created in the database and get
a client authenticated with their token.
"""
# Django must be set up before the backend modules are imported
# ruff: noqa: E402

import os

import django
import pytest
from dotenv import load_dotenv

load_dotenv()
os.environ.setdefault('DJANGO_SETTINGS_MODULE', 'netdoc.settings.test')
django.setup()

from apps.core.models import Tenant
from device_outputs import RAW_PAYLOAD
from django.contrib.auth import get_user_model
from rest_framework.authtoken.models import Token

# Throwaway credentials, only valid in the temporary test database
PASSWORD = '986629a7ca89202a3ef2ae1dd9d5fb37'


@pytest.fixture
def tenant(db):
    """The tenant the tests work in."""
    return Tenant.objects.create(name='tenant-a')


@pytest.fixture
def create_user(tenant):
    """Create `<role>@<tenant>`: a tenant member, or a `superuser` without tenant."""

    def create(role, of=None):
        """Create the user, in the given tenant or the default one."""
        of = of or tenant
        if role == 'superuser':
            attributes = {'username': role, 'is_superuser': True}
        else:
            username = f'{role}-{of.name}'
            attributes = {
                'username': username,
                'tenant': of,
                'role': role,
                'email': f'{username}@example.com',
            }
        return get_user_model().objects.create_user(password=PASSWORD, **attributes)

    return create


@pytest.fixture
def client_as(create_user, client_factory, live_server):
    """Return a client authenticated as a new user with the given role."""

    def build(role, of=None, **kwargs):
        """Create the user and return its client."""
        token = Token.objects.create(user=create_user(role, of))
        return client_factory(live_server.url, token.key, **kwargs)

    return build


@pytest.fixture
def admin(client_as):
    """A client of a tenant admin."""
    return client_as('admin')


@pytest.fixture
def collector(client_as, admin):
    """A registered and active collector."""
    client = client_as('collector')
    registered = client.collectors_heartbeat(name='collector@example.com', version='0.1.0')
    admin.collectors_update(registered.id, is_active=True)
    return client


@pytest.fixture
def discovered(admin, collector):
    """Run the discovery of one device and return the admin client."""
    site = admin.sites_add(name='test-site')
    canonical = admin.canonical_devices_add(
        label='router1',
        identifiers={'hostname': 'router1'},
        site=site.id,
        discovery_mode='netmiko:cisco:ios:ssh',
        is_discoverable=True,
    )
    admin.discoveries_add()
    job = collector.discovery_jobs_claim()
    collector.discovery_jobs_push_discovered_device(
        id=job.id,
        claim_token=job.claim_token,
        canonical_device=canonical.id,
        idempotency_key=job.idempotency_key,
        raw_payload=RAW_PAYLOAD,
    )
    collector.discovery_jobs_complete(
        id=job.id, claim_token=job.claim_token, status='completed', logs=[]
    )
    return admin
