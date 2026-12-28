"""Create, read, update and delete: returned model and effect on the database."""

import pytest
from apps.core.models import Tenant
from apps.discovery.models import Credential
from apps.inventory.models import CanonicalDevice, Site
from django.contrib.auth import get_user_model

pytestmark = pytest.mark.django_db(transaction=True, databases='__all__')


def test_tenants(client_as):
    """Tenant create, read, update and delete."""
    client = client_as('superuser')
    before = client.tenants_list().count
    tenant = client.tenants_add(name='test-tenant', is_active=True, max_snapshots=3)

    assert client.tenants_list().count == before + 1
    assert client.tenants_get(tenant.id).name == 'test-tenant'
    assert client.tenants_get(tenant.name).id == tenant.id

    updated = client.tenants_update(
        tenant.id, name='test-new-tenant', is_active=False, max_snapshots=1
    )
    assert (updated.name, updated.is_active, updated.max_snapshots) == ('test-new-tenant', False, 1)
    assert Tenant.objects.get(id=tenant.id).name == 'test-new-tenant'

    client.tenants_delete(tenant.id)
    assert not Tenant.objects.filter(id=tenant.id).exists()


@pytest.mark.parametrize(
    ('filters', 'matches'),
    [
        ({'name': 'test-tenant-01'}, 1),
        ({'name_in': 'test-tenant'}, 2),
        ({'name': 'nonexistent'}, 0),
        ({'name_in': 'nonexistent'}, 0),
    ],
)
def test_tenant_filters(client_as, filters, matches):
    """Tenant filters select by exact and partial name."""
    client = client_as('superuser')
    for name in ('test-tenant-01', 'test-tenant-02', 'test-03'):
        client.tenants_add(name=name, is_active=True, max_snapshots=3)

    assert client.tenants_list(**filters).count == matches


def test_users(admin):
    """User create, read, update and delete."""
    users = get_user_model().objects
    user = admin.users_add(
        username='test-user',
        password='test-password',
        is_active=True,
        role='admin',
        first_name='First',
        last_name='Last',
        email='first.last@example.com',
    )
    assert users.get(id=user.id).check_password('test-password')
    assert admin.users_list().count == 2
    assert admin.users_get(user.id).username == 'test-user'
    assert admin.users_get(user.username).id == user.id

    updated = admin.users_update(
        user.id,
        username='test-new-user',
        is_active=False,
        role='viewer',
        first_name='New',
        last_name='Name',
        email='new.name@example.com',
    )
    assert (updated.username, updated.is_active) == ('test-new-user', False)
    stored = users.get(id=user.id)
    assert (stored.username, stored.role, stored.email) == (
        'test-new-user',
        'viewer',
        'new.name@example.com',
    )

    admin.users_delete(user.id)
    assert not users.filter(id=user.id).exists()


def test_own_profile(admin):
    """A user changes their own password."""
    assert admin.users_current_get().username == 'admin-tenant-a'
    admin.users_current_update(password='new-password')
    user = get_user_model().objects.get(username='admin-tenant-a')
    assert user.check_password('new-password')


def test_sites(admin):
    """Site create, read, update and delete."""
    existing = admin.sites_list().count
    site = admin.sites_add(name='test-site')

    assert admin.sites_list().count == existing + 1
    assert admin.sites_get(site.id).name == 'test-site'
    assert admin.sites_update(site.id, name='test-new-site', city='Milano').city == 'Milano'
    assert Site.objects.unfiltered().get(id=site.id).name == 'test-new-site'
    admin.sites_child_sites_list(site.id)

    admin.sites_delete(site.id)
    assert not Site.objects.unfiltered().filter(id=site.id).exists()


def test_credentials(admin):
    """Credential create, read, update and delete."""
    credential = admin.credentials_add(
        label='test-credential', username='user', password='test-password'
    )
    stored = Credential.objects.unfiltered().get(id=credential.id)
    assert stored.password == 'test-password'
    assert admin.credentials_list().count == 1
    assert admin.credentials_get(credential.id).username == 'user'

    assert admin.credentials_update(credential.id, label='renamed').label == 'renamed'
    assert Credential.objects.unfiltered().get(id=credential.id).label == 'renamed'

    admin.credentials_delete(credential.id)
    assert not Credential.objects.unfiltered().filter(id=credential.id).exists()


def test_canonical_devices(admin):
    """Canonical device create, read, update and delete."""
    site = admin.sites_add(name='test-site')
    device = admin.canonical_devices_add(
        label='test-canonical-device', identifiers={'hostname': 'r1'}, site=site.id
    )
    assert admin.canonical_devices_list().count == 1
    assert admin.canonical_devices_get(device.id).label == 'test-canonical-device'

    assert admin.canonical_devices_update(device.id, label='renamed').label == 'renamed'
    assert CanonicalDevice.objects.unfiltered().get(id=device.id).label == 'renamed'

    admin.canonical_devices_delete(device.id)
    assert not CanonicalDevice.objects.unfiltered().filter(id=device.id).exists()


def test_audit_logs(admin):
    """A write is recorded in the audit log."""
    admin.users_add(username='test-user', password='test-password', role='admin')

    logs = admin.audit_logs_list()
    assert logs.count == 1
    assert admin.audit_logs_get(logs.results[0].id).id == logs.results[0].id
