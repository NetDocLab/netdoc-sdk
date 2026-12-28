"""A tenant can neither see nor change the data of another one."""

import pytest
from apps.core.models import Tenant
from apps.discovery.models import Credential
from apps.inventory.models import CanonicalDevice, Site

from netdoc_sdk.exceptions import NotFoundError

pytestmark = pytest.mark.django_db(transaction=True, databases='__all__')


@pytest.fixture
def intruder(client_as, db):
    """An admin of a second tenant."""
    return client_as('admin', of=Tenant.objects.create(name='tenant-b'))


@pytest.mark.parametrize(
    ('resource', 'model', 'field', 'fields'),
    [
        ('sites', Site, 'name', {'name': 'private'}),
        ('credentials', Credential, 'label', {'label': 'private'}),
        (
            'canonical_devices',
            CanonicalDevice,
            'label',
            {'label': 'private', 'identifiers': {'hostname': 'private'}},
        ),
    ],
)
def test_resources_are_isolated(admin, intruder, resource, model, field, fields):
    """Another tenant cannot list, read, change or delete a resource."""
    if resource == 'canonical_devices':
        fields = fields | {'site': admin.sites_add(name='test-site').id}
    created = getattr(admin, f'{resource}_add')(**fields)

    assert created.id not in [item.id for item in getattr(intruder, f'{resource}_list')().results]
    for action, arguments in [('get', {}), ('update', {field: 'stolen'}), ('delete', {})]:
        with pytest.raises(NotFoundError):
            getattr(intruder, f'{resource}_{action}')(created.id, **arguments)

    assert getattr(model.objects.unfiltered().get(id=created.id), field) == 'private'


def test_users_are_isolated(admin, intruder):
    """Another tenant cannot see or delete a user."""
    own = admin.users_current_get()
    assert own.id not in [user.id for user in intruder.users_list().results]
    with pytest.raises(NotFoundError):
        intruder.users_get(own.id)
    with pytest.raises(NotFoundError):
        intruder.users_delete(own.id)
    assert admin.users_current_get().id == own.id
