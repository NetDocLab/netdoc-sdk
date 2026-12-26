"""Endpoints not reached by the workflow tests, called against one real discovery.

Only the sync client is used: endpoint methods are defined once for both clients.
"""

import runpy
from pathlib import Path

import pydantic
import pytest

from netdoc_sdk.client import NetDocSyncClient
from netdoc_sdk.models._generated_models import UserDetailRequest

# Device outputs are shared with the discovery workflow test
DATA = runpy.run_path(str(Path(__file__).with_name('test_005_discovery_workflow-sync.py')))

pytestmark = pytest.mark.django_db(transaction=True, databases='__all__')


@pytest.fixture
def discovered(admin_sync_client, live_server):
    """Run one discovery and return the admin client."""
    admin = admin_sync_client
    admin.users_add(username='test-collector', password='test-password', role='collector')
    collector = NetDocSyncClient.from_credentials(
        live_server.url, 'test-collector', 'test-password'
    )
    registered = collector.collectors_heartbeat(name='collector@example.com', version='0.1.0')
    admin.collectors_update(registered.id, is_active=True)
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
        logs=[],
        raw_payload={
            'raw_outputs': {
                'show version': DATA['RAW_SHOW_VERSION'],
                'show interfaces': DATA['RAW_SHOW_INTERFACES'],
            },
            'parsed_outputs': {
                'show version': DATA['PARSED_SHOW_VERSION'],
                'show interfaces': DATA['PARSED_SHOW_INTERFACES'],
            },
        },
    )
    collector.discovery_jobs_complete(
        id=job.id, claim_token=job.claim_token, status='completed', logs=[]
    )
    yield admin
    collector.close()
    admin.close()


def _backend_schema_bug(reason):
    return pytest.mark.xfail(raises=pydantic.ValidationError, reason=reason, strict=True)


def _first_id(page):
    return page.results[0].id


def test_inventory_lists(discovered):
    for method in (
        discovered.arp_entries_list,
        discovered.canonical_endpoints_list,
        discovered.endpoints_list,
        discovered.ip_addresses_list,
        discovered.mac_entries_list,
        discovered.routes_list,
        discovered.vlans_list,
        discovered.vrfs_list,
        discovered.logs_list,
        discovered.audit_logs_list,
    ):
        method()
    discovered.endpoints_search_list(q='router')
    discovered.audit_logs_get(_first_id(discovered.audit_logs_list()))


def test_device_endpoints(discovered):
    device_id = _first_id(discovered.devices_list())
    canonical_id = _first_id(discovered.canonical_devices_list())

    assert discovered.devices_get(device_id).id == device_id
    assert discovered.devices_interfaces_list(device_id).count > 0
    for method in (
        discovered.devices_aggregation_member_state_reports_list,
        discovered.devices_cache_sources_get,
        discovered.devices_ip_forwarding_sources_list,
        discovered.devices_ipv6_sources_get,
        discovered.devices_mtu_sources_get,
        discovered.devices_multi_chassis_lag_forwarding_reports_list,
        discovered.devices_routes_list,
        discovered.endpoints_by_device_list,
    ):
        method(device_id)
    discovered.devices_from_canonical_device_get(
        canonical_device_id=canonical_id, snapshot_id=_first_id(discovered.snapshots_list())
    )
    assert discovered.canonical_devices_history(canonical_id).count == 1


def test_interface_endpoints(discovered):
    interface_id = _first_id(discovered.interfaces_list())

    assert discovered.interfaces_get(interface_id).id == interface_id
    for method in (
        discovered.interfaces_effective_l2_forwarding_reports_list,
        discovered.interfaces_ip_forwarding_sources_list,
        discovered.interfaces_mtu_sources_get,
        discovered.interfaces_multi_chassis_lag_forwarding_reports_list,
        discovered.interfaces_vlan_forwarding_reports_list,
    ):
        method(interface_id)


def test_tenant_and_site_endpoints(discovered):
    assert discovered.tenants_current().name == 'conftest-tenant'
    discovered.sites_child_sites_list(_first_id(discovered.sites_list()))


def test_snapshot_endpoints(discovered):
    snapshot_id = _first_id(discovered.snapshots_list())

    assert discovered.snapshots_latest().id == snapshot_id
    assert discovered.snapshots_update(snapshot_id, label='renamed').label == 'renamed'
    discovered.snapshots_delete(snapshot_id)
    assert discovered.snapshots_latest() is None


def test_discovery_schedule_endpoints(discovered):
    schedule = discovered.discovery_schedules_add(name='nightly', daily_time='01:00:00')
    assert discovered.discovery_schedules_list().count == 1
    discovered.discovery_schedules_get(schedule.id)
    assert discovered.discovery_schedules_update(schedule.id, enabled=False).enabled is False
    discovered.discovery_schedules_delete(schedule.id)


def test_topology_build_and_findings(discovered):
    # Only operators may request a build
    discovered.users_add(username='test-operator', password='test-password', role='operator')
    snapshot_id = _first_id(discovered.snapshots_list())
    with NetDocSyncClient.from_credentials(
        discovered.base_url, 'test-operator', 'test-password'
    ) as operator:
        operator.topology_build_add(snapshot=snapshot_id)
    discovered.topology_findings_list(snapshot=snapshot_id)


@_backend_schema_bug('openapi.yaml declares SnapshotDetail, the backend returns counters')
def test_snapshot_stats(discovered):
    discovered.snapshots_stats(_first_id(discovered.snapshots_list()))


@_backend_schema_bug('openapi.yaml declares TenantDetail, the backend returns a snapshot')
@pytest.mark.parametrize('action', ['snapshots_pin', 'snapshots_unpin'])
def test_snapshot_pinning(discovered, action):
    getattr(discovered, action)(_first_id(discovered.snapshots_list()))


@_backend_schema_bug('openapi.yaml requires member_node_ids, the backend omits it')
def test_topology_list(discovered):
    discovered.topology_list(snapshot=_first_id(discovered.snapshots_list()), topology_layer='L2')


def test_secret_from_a_model_reaches_the_backend(discovered):
    request = UserDetailRequest(username='test-secret', password='test-password', role='viewer')
    discovered.users_add(request)
    # Logging in only works if the backend received the real password, not the mask
    NetDocSyncClient.from_credentials(discovered.base_url, 'test-secret', 'test-password').close()
