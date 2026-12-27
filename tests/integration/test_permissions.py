"""What each role may do, including the effect of a refused write."""

import pytest
from apps.inventory.models import Site

from netdoc_sdk.exceptions import PermissionDeniedError

pytestmark = pytest.mark.django_db(transaction=True, databases='__all__')

CALLS = {
    'read sites': lambda client: client.sites_list(),
    'add site': lambda client: client.sites_add(name='by-role'),
    'read credentials': lambda client: client.credentials_list(),
    'add user': lambda client: client.users_add(
        username='by-role', password='test-password', role='viewer'
    ),
    'read audit logs': lambda client: client.audit_logs_list(),
    'read logs': lambda client: client.logs_list(),
    'update own profile': lambda client: client.users_current_update(first_name='Name'),
    'heartbeat': lambda client: client.collectors_heartbeat(name='c@example.com', version='1.0.0'),
    'list tenants': lambda client: client.tenants_list(),
}


@pytest.mark.parametrize(
    ('role', 'allowed'),
    [
        (
            'admin',
            {
                'read sites',
                'add site',
                'read credentials',
                'add user',
                'read audit logs',
                'read logs',
                'update own profile',
            },
        ),
        (
            'operator',
            {'read sites', 'add site', 'read credentials', 'read logs', 'update own profile'},
        ),
        ('viewer', {'read sites', 'update own profile'}),
        ('collector', {'update own profile', 'heartbeat'}),
    ],
)
def test_role_permissions(client_as, role, allowed):
    """Each role is accepted exactly on its allowed calls."""
    client = client_as(role)
    accepted = set()
    for name, call in CALLS.items():
        try:
            call(client)
        except PermissionDeniedError:
            continue
        accepted.add(name)

    assert accepted == allowed
    assert Site.objects.unfiltered().filter(name='by-role').exists() == ('add site' in allowed)


def test_only_a_superuser_manages_tenants(client_as):
    """A superuser can list the tenants."""
    tenants = client_as('superuser').tenants_list()
    assert 'tenant-a' in [tenant.name for tenant in tenants.results]


def test_only_a_collector_claims_jobs(admin):
    """An admin cannot claim a job."""
    with pytest.raises(PermissionDeniedError):
        admin.discovery_jobs_claim()
