"""Endpoints not reached by the other tests, called against one real discovery."""

import pydantic
import pytest

from netdoc_sdk.exceptions import NotFoundError, ValidationError
from netdoc_sdk.models._generated_models import UserDetailRequest

pytestmark = pytest.mark.django_db(transaction=True, databases='__all__')

UNKNOWN_ID = '00000000-0000-0000-0000-000000000000'


def _backend_schema_bug(reason):
    """Mark a test that fails because openapi.yaml differs from the backend."""
    return pytest.mark.xfail(raises=pydantic.ValidationError, reason=reason, strict=True)


def _first_id(page):
    """Return the id of the first result of a page."""
    return page.results[0].id


def test_inventory_lists(discovered):
    """The inventory lists answer and parse."""
    for name in (
        'arp_entries',
        'canonical_endpoints',
        'endpoints',
        'ip_addresses',
        'mac_entries',
        'routes',
        'vlans',
        'vrfs',
        'logs',
        'audit_logs',
    ):
        page = getattr(discovered, f'{name}_list')()
        assert page.count >= len(page.results)
    assert discovered.endpoints_search_list(q='router').count >= 0


def test_unknown_identifiers(admin):
    """The discovery fixture produces none of these objects: only the route is checked."""
    for name in (
        'arp_entries_get',
        'canonical_endpoints_get',
        'canonical_endpoints_history',
        'endpoints_get',
        'ip_addresses_get',
        'logs_get',
        'mac_entries_get',
        'routes_get',
        'vlans_get',
        'vrfs_get',
        'vrfs_ip_forwarding_sources_list',
    ):
        with pytest.raises(NotFoundError):
            getattr(admin, name)(UNKNOWN_ID)


def test_device_endpoints(discovered):
    """The device sub-resources answer and parse."""
    device_id = _first_id(discovered.devices_list())
    canonical_id = _first_id(discovered.canonical_devices_list())

    assert discovered.devices_get(device_id).id == device_id
    assert discovered.devices_interfaces_list(device_id).count > 0
    for name in (
        'aggregation_member_state_reports_list',
        'cache_sources_get',
        'ip_forwarding_sources_list',
        'ipv6_sources_get',
        'mtu_sources_get',
        'multi_chassis_lag_forwarding_reports_list',
        'routes_list',
    ):
        getattr(discovered, f'devices_{name}')(device_id)
    discovered.endpoints_by_device_list(device_id)
    from_canonical = discovered.devices_from_canonical_device_get(
        canonical_device_id=canonical_id, snapshot_id=_first_id(discovered.snapshots_list())
    )
    assert from_canonical.id == device_id
    assert discovered.canonical_devices_history(canonical_id).count == 1
    # A lookup needs a forwarding context, which this discovery does not produce
    with pytest.raises(ValidationError):
        discovered.routes_lookup_get()


def test_interface_endpoints(discovered):
    """The interface sub-resources answer and parse."""
    interface_id = _first_id(discovered.interfaces_list())

    assert discovered.interfaces_get(interface_id).id == interface_id
    for name in (
        'effective_l2_forwarding_reports_list',
        'ip_forwarding_sources_list',
        'mtu_sources_get',
        'multi_chassis_lag_forwarding_reports_list',
        'vlan_forwarding_reports_list',
    ):
        getattr(discovered, f'interfaces_{name}')(interface_id)


def test_tenant_and_site_endpoints(discovered, tenant):
    """The current tenant and the child sites can be read."""
    assert discovered.tenants_current().name == tenant.name
    discovered.sites_child_sites_list(_first_id(discovered.sites_list()))


def test_snapshot_endpoints(discovered):
    """A snapshot can be read, renamed and deleted."""
    snapshot_id = _first_id(discovered.snapshots_list())

    assert discovered.snapshots_latest().id == snapshot_id
    assert discovered.snapshots_update(snapshot_id, label='renamed').label == 'renamed'
    discovered.snapshots_delete(snapshot_id)
    assert discovered.snapshots_latest() is None


def test_topology_build_and_findings(client_as, discovered):
    """An operator requests a build and findings are listed."""
    snapshot_id = _first_id(discovered.snapshots_list())
    # Only operators may request a build
    build = client_as('operator').topology_build_add(snapshot=snapshot_id)

    assert build.id
    assert discovered.topology_findings_list(snapshot=snapshot_id) == []


def _projection(client):
    """topology_list cannot parse the projection (see test_topology_list): read it raw."""
    snapshot_id = _first_id(client.snapshots_list())
    params = {'snapshot': snapshot_id, 'topology_layer': 'L2'}
    projection = client.run(client.client.get('api/v1/topology/', params=params)).json()
    build = {'snapshot': snapshot_id, 'expected_build': projection['build']['id']}
    return projection['nodes'][0]['id'], build


def test_topology_node_endpoints(discovered):
    """The topology node sub-resources answer as expected."""
    node_id, build = _projection(discovered)
    interface_id = _first_id(discovered.interfaces_list())

    mtu = discovered.topology_nodes_effective_mtu_get(
        node_id, scope='ipv4', interface=interface_id, **build
    )
    assert mtu.interface_settings
    discovered.topology_nodes_ip_forwarding_get(node_id, family=4, **build)
    for protocol in ('glbp', 'hsrp', 'vrrp'):
        sources = getattr(discovered, f'topology_nodes_{protocol}_sources_list')
        assert sources(node_id, **build) == []
    # A device node has neither layer 2 paths nor subnet sources
    for name, identifier in (
        ('topology_nodes_l2_paths_get', node_id),
        ('topology_nodes_subnet_sources_get', node_id),
        ('topology_relationships_get', UNKNOWN_ID),
        ('topology_findings_get', UNKNOWN_ID),
    ):
        with pytest.raises(NotFoundError):
            getattr(discovered, name)(identifier, **build)


@_backend_schema_bug('openapi.yaml declares SnapshotDetail, the backend returns counters')
def test_snapshot_stats(discovered):
    """Reading the statistics of a snapshot."""
    discovered.snapshots_stats(_first_id(discovered.snapshots_list()))


@_backend_schema_bug('openapi.yaml declares TenantDetail, the backend returns a snapshot')
@pytest.mark.parametrize('action', ['snapshots_pin', 'snapshots_unpin'])
def test_snapshot_pinning(discovered, action):
    """Pinning and unpinning a snapshot."""
    getattr(discovered, action)(_first_id(discovered.snapshots_list()))


@_backend_schema_bug('openapi.yaml requires member_node_ids, the backend omits it')
def test_topology_list(discovered):
    """Reading the topology of a snapshot."""
    discovered.topology_list(snapshot=_first_id(discovered.snapshots_list()), topology_layer='L2')


@_backend_schema_bug('openapi.yaml requires member_node_ids, the backend omits it')
def test_topology_node(discovered):
    """Reading one topology node."""
    node_id, build = _projection(discovered)
    discovered.topology_nodes_get(node_id, **build)


def test_secret_from_a_model_reaches_the_backend(admin, client_factory, live_server):
    """A password set on a model arrives in clear."""
    admin.users_add(
        UserDetailRequest(username='test-secret', password='test-password', role='viewer')
    )
    # Logging in only works if the backend received the real password, not the mask
    client_factory.from_credentials(live_server.url, 'test-secret', 'test-password')
