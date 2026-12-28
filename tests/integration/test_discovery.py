"""Collectors, discovery runs and the jobs they produce."""

import pytest
from apps.discovery.models import RawOutput
from apps.inventory.models import CanonicalDevice
from device_outputs import RAW_PAYLOAD

from netdoc_sdk.exceptions import NetDocError

pytestmark = pytest.mark.django_db(transaction=True, databases='__all__')


def _log(message):
    """Return a log entry as a collector sends it."""
    return {
        'level': 'INFO',
        'message': message,
        'context': {'cmdline': 'poetry run netdoc-collector'},
        'module': 'log',
        'func_name': 'log_message',
        'line_no': 24,
        'hostname': 'collector.example.com',
        'process': 132,
        'thread_name': 'Thread-109',
    }


def _canonical_device(admin, **fields):
    """Create a discoverable device in a new site."""
    site = admin.sites_add(name='test-site')
    return admin.canonical_devices_add(
        label='router1.example.com',
        discovery_mode='netmiko:cisco:ios:ssh',
        is_discoverable=True,
        identifiers={'hostname': 'router1'},
        site=site.id,
        **fields,
    )


def test_collectors(admin, collector):
    """A registered collector can be read, updated and deleted."""
    registered = admin.collectors_list()
    assert registered.count == 1
    collector_id = registered.results[0].id
    assert admin.collectors_get(collector_id).id == collector_id
    assert admin.collectors_update(collector_id, is_active=False).is_active is False

    admin.collectors_delete(collector_id)
    assert admin.collectors_list().count == 0


def test_claim_without_queued_jobs(collector):
    """Claiming with nothing queued returns None."""
    assert collector.discovery_jobs_claim() is None


def test_cancel_a_run(admin, collector):
    """Only one run may be open, and it can be cancelled."""
    run = admin.discoveries_add()
    assert admin.discoveries_list().count == 1
    assert admin.discoveries_get(run.id).id == run.id
    admin.discoveries_jobs_list(run.id)

    # Only one run may be open
    with pytest.raises(NetDocError):
        admin.discoveries_add()

    admin.discoveries_cancel(run.id)
    assert admin.discoveries_get(run.id).status.value == 'cancelled'


def test_discovery_job(admin, collector):
    """A claimed job stores the pushed output and builds a snapshot."""
    device = _canonical_device(admin)
    run = admin.discoveries_add()

    job = collector.discovery_jobs_claim()
    assert len(job.inventory['all']['hosts']) == 1
    # The collector does not scan networks, so it gets no credentials
    assert (job.known_ip_addresses, job.network_ranges, job.credentials) == ([], [], [])

    collector.discovery_jobs_push_discovered_device(
        id=job.id,
        claim_token=job.claim_token,
        canonical_device=device.id,
        idempotency_key=job.idempotency_key,
        logs=[_log("Running netmiko command 'show version'")],
        raw_payload=RAW_PAYLOAD,
    )
    collector.discovery_jobs_complete(
        id=job.id, claim_token=job.claim_token, status='completed', logs=[_log('Closing job')]
    )

    assert admin.discoveries_get(run.id).status.value == 'completed'
    jobs = admin.discoveries_jobs_list(run.id)
    assert jobs.count == 1
    assert jobs.results[0].status.value == 'completed'
    assert admin.logs_list().count == 2
    outputs = admin.discovery_jobs_logs(job.id)
    assert outputs.count == 1
    assert outputs.results[0].status.value == 'parsed'
    stored = RawOutput.objects.unfiltered().get()
    assert stored.status == 'parsed'
    assert len(stored.raw_payload['raw_outputs']['show version']) > 10
    assert 'show version' in stored.raw_payload['parsed_outputs']
    snapshots = admin.snapshots_list()
    assert snapshots.count == 1
    assert admin.snapshots_get(snapshots.results[0].id).id == snapshots.results[0].id


def test_failed_job(admin, collector):
    """A job completed as failed is reported as such."""
    _canonical_device(admin)
    run = admin.discoveries_add()
    job = collector.discovery_jobs_claim()

    collector.discovery_jobs_complete(
        id=job.id, claim_token=job.claim_token, status='failed', logs=[]
    )

    assert admin.discoveries_jobs_list(run.id).results[0].status.value == 'failed'


def _scanning_job(admin, collector):
    """Claim a job of a collector that also scans networks."""
    collector_id = admin.collectors_list().results[0].id
    admin.collectors_update(
        collector_id,
        is_active=True,
        scan_networks=True,
        network_ranges=['10.0.1.0/24', '10.0.2.0/24'],
    )
    admin.discoveries_add()
    return collector.discovery_jobs_claim()


def _push_scanned(collector, job, credential):
    """Push the output of a device found by scanning."""
    collector.discovery_jobs_push_discovered_device(
        id=job.id,
        claim_token=job.claim_token,
        idempotency_key=job.idempotency_key,
        raw_payload=RAW_PAYLOAD,
        discovery_mode='netmiko:cisco:ios:ssh',
        discovery_address='10.0.3.254',
        credential=credential.id,
    )


def _assert_completed(admin, job):
    """Check that the run and its job are completed."""
    assert admin.discoveries_get(job.run).status.value == 'completed'
    jobs = admin.discoveries_jobs_list(job.run)
    assert [item.status.value for item in jobs.results] == ['completed']


def test_scan_of_a_known_device(admin, collector):
    """A scanned known device is a duplicate and gains the address."""
    credential = admin.credentials_add(label='test', username='admin', password='cisco')
    device = _canonical_device(admin, credential=credential.id)
    job = _scanning_job(admin, collector)
    assert len(job.inventory['all']['hosts']) == 1
    assert job.credentials[0]['password'] == 'cisco'

    collector.discovery_jobs_push_discovered_device(
        id=job.id,
        claim_token=job.claim_token,
        canonical_device=device.id,
        idempotency_key=job.idempotency_key,
        raw_payload=RAW_PAYLOAD,
    )
    _push_scanned(collector, job, credential)
    collector.discovery_jobs_complete(id=job.id, claim_token=job.claim_token, status='completed')

    _assert_completed(admin, job)
    first, second = RawOutput.objects.unfiltered().order_by('created_at')
    assert (first.status, first.canonical_device_id is None) == ('parsed', False)
    assert 'show version' in first.raw_payload['parsed_outputs']
    assert (second.status, second.canonical_device_id) == ('duplicated', None)
    assert admin.devices_list().count == 1
    stored = CanonicalDevice.objects.unfiltered().get()
    assert '10.0.3.254' in stored.secondary_ip_addresses


def test_scan_of_a_new_device(admin, collector):
    """A scanned new device is added to the inventory."""
    credential = admin.credentials_add(label='test', username='admin', password='cisco')
    admin.sites_add(name='test-site')
    job = _scanning_job(admin, collector)

    _push_scanned(collector, job, credential)
    collector.discovery_jobs_complete(id=job.id, claim_token=job.claim_token, status='completed')

    _assert_completed(admin, job)
    output = RawOutput.objects.unfiltered().get()
    assert (output.status, output.canonical_device) == ('parsed', None)
    assert 'show version' in output.raw_payload['raw_outputs']
    assert admin.devices_list().count == 1
    canonical = admin.canonical_devices_list()
    assert canonical.count == 1
    assert '10.0.3.254' in canonical.results[0].mgmt_address


def test_schedules(admin):
    """A discovery schedule can be created, changed and deleted."""
    schedule = admin.discovery_schedules_add(name='nightly', daily_time='01:00:00')
    assert admin.discovery_schedules_list().count == 1
    assert admin.discovery_schedules_get(schedule.id).name == 'nightly'
    assert admin.discovery_schedules_update(schedule.id, enabled=False).enabled is False
    admin.discovery_schedules_delete(schedule.id)
    assert admin.discovery_schedules_list().count == 0
