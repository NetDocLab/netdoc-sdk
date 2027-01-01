# GENERATED FILE - do not edit manually.
# Run: python update_data.py

"""One method for each API operation."""

from __future__ import annotations

from abc import abstractmethod
from collections.abc import Iterable, Mapping
from typing import Any

from pydantic import BaseModel

from netdoc_sdk.models._generated_models import (
    VLAN,
    AggregationMemberStateReport,
    ARPEntry,
    AuditLogDetail,
    AuthToken,
    BroadcastDomainPathInspection,
    CanonicalDeviceDetail,
    CanonicalEndpoint,
    CollectorDetail,
    CredentialDetail,
    DeviceCacheSources,
    DeviceDetail,
    DiscoveryJobClaim,
    DiscoveryJobStatus,
    DiscoveryRunDetail,
    DiscoverySchedule,
    EffectiveL2Forwarding,
    EffectiveMTUInspection,
    EndpointDetail,
    GLBPGroup,
    HSRPGroup,
    InterfaceDetail,
    InterfaceVLANForwardingReport,
    IPAddress,
    IPForwardingControl,
    IPForwardingInspection,
    IPv6DeviceSources,
    LogRecordDetail,
    MACEntry,
    MTUSourceInspection,
    MultiChassisLAGForwardingReport,
    PaginatedARPEntryList,
    PaginatedAuditLogDetailList,
    PaginatedCanonicalDeviceListList,
    PaginatedCanonicalEndpointList,
    PaginatedCollectorListList,
    PaginatedCredentialListList,
    PaginatedDeviceListList,
    PaginatedDiscoveryDeviceList,
    PaginatedDiscoveryJobDetailList,
    PaginatedDiscoveryRunDetailList,
    PaginatedDiscoveryScheduleList,
    PaginatedEndpointListList,
    PaginatedInterfaceListList,
    PaginatedIPAddressList,
    PaginatedLogRecordDetailList,
    PaginatedMACEntryList,
    PaginatedRawOutputListList,
    PaginatedRouteEntryList,
    PaginatedSiteListList,
    PaginatedSnapshotListList,
    PaginatedTenantListList,
    PaginatedUserListList,
    PaginatedVLANList,
    PaginatedVRFList,
    RouteEntry,
    RouteLookupResponse,
    SiteDetail,
    SnapshotDetail,
    SnapshotStats,
    SubnetSourceInspection,
    TenantDetail,
    TopologyBuild,
    TopologyFinding,
    TopologyNodeDetail,
    TopologyProjection,
    TopologyRelationshipDetail,
    UserDetail,
    VRFDetail,
    VRRPGroup,
)

JsonMapping = Mapping[str, Any] | BaseModel


class _GeneratedEndpoints:
    """Auto-generated endpoint methods - do not edit manually.

    Inherited by _NetDocClientBase, which implements the abstract methods.
    """

    @abstractmethod
    def _request(
        self,
        method: str,
        path: str,
        *,
        expected_status: int | Iterable[int],
        headers: Mapping[str, str] | None = None,
        json: Any | None = None,
        params: Mapping[str, Any] | None = None,
        response_model: Any = None,
    ) -> Any:
        """Send a request and parse the response."""

    @abstractmethod
    def _serialize_body(
        self, body: JsonMapping | None = None, **fields: Any
    ) -> dict[str, Any] | None:
        """Build the JSON body of a request."""

    @abstractmethod
    def _path_param(self, value: str) -> str:
        """Validate a value placed in the URL path."""

    def arp_entries_list(self, **params: Any) -> PaginatedARPEntryList:
        """List ARP entries"""
        return self._request(
            'GET',
            'arp-entries/',
            params=params,
            expected_status=200,
            response_model=PaginatedARPEntryList,
        )

    def arp_entries_get(self, id: str) -> ARPEntry:
        """Get ARP entry details"""
        id = self._path_param(id)
        return self._request(
            'GET',
            f'arp-entries/{id}/',
            expected_status=200,
            response_model=ARPEntry,
        )

    def audit_logs_list(self, **params: Any) -> PaginatedAuditLogDetailList:
        """List audit logs"""
        return self._request(
            'GET',
            'audit-logs/',
            params=params,
            expected_status=200,
            response_model=PaginatedAuditLogDetailList,
        )

    def audit_logs_get(self, id: str) -> AuditLogDetail:
        """Get audit log details"""
        id = self._path_param(id)
        return self._request(
            'GET',
            f'audit-logs/{id}/',
            expected_status=200,
            response_model=AuditLogDetail,
        )

    def canonical_devices_list(self, **params: Any) -> PaginatedCanonicalDeviceListList:
        """List canonical devices"""
        return self._request(
            'GET',
            'canonical-devices/',
            params=params,
            expected_status=200,
            response_model=PaginatedCanonicalDeviceListList,
        )

    def canonical_devices_add(
        self, data: JsonMapping | None = None, **fields: Any
    ) -> CanonicalDeviceDetail:
        """Create canonical device"""
        return self._request(
            'POST',
            'canonical-devices/',
            json=self._serialize_body(data, **fields),
            expected_status=201,
            response_model=CanonicalDeviceDetail,
        )

    def canonical_devices_get(self, id: str) -> CanonicalDeviceDetail:
        """Get canonical device details"""
        id = self._path_param(id)
        return self._request(
            'GET',
            f'canonical-devices/{id}/',
            expected_status=200,
            response_model=CanonicalDeviceDetail,
        )

    def canonical_devices_update(
        self, id: str, data: JsonMapping | None = None, **fields: Any
    ) -> CanonicalDeviceDetail:
        """Update canonical device"""
        id = self._path_param(id)
        return self._request(
            'PATCH',
            f'canonical-devices/{id}/',
            json=self._serialize_body(data, **fields),
            expected_status=200,
            response_model=CanonicalDeviceDetail,
        )

    def canonical_devices_delete(self, id: str) -> None:
        """Delete canonical device"""
        id = self._path_param(id)
        return self._request(
            'DELETE',
            f'canonical-devices/{id}/',
            expected_status=204,
        )

    def canonical_devices_history(self, id: str, **params: Any) -> PaginatedDeviceListList:
        """Get device history"""
        id = self._path_param(id)
        return self._request(
            'GET',
            f'canonical-devices/{id}/history/',
            params=params,
            expected_status=200,
            response_model=PaginatedDeviceListList,
        )

    def canonical_endpoints_list(self, **params: Any) -> PaginatedCanonicalEndpointList:
        """List canonical endpoints"""
        return self._request(
            'GET',
            'canonical-endpoints/',
            params=params,
            expected_status=200,
            response_model=PaginatedCanonicalEndpointList,
        )

    def canonical_endpoints_get(self, id: str) -> CanonicalEndpoint:
        """Get canonical endpoint details"""
        id = self._path_param(id)
        return self._request(
            'GET',
            f'canonical-endpoints/{id}/',
            expected_status=200,
            response_model=CanonicalEndpoint,
        )

    def canonical_endpoints_history(self, id: str, **params: Any) -> PaginatedEndpointListList:
        """Get endpoint history"""
        id = self._path_param(id)
        return self._request(
            'GET',
            f'canonical-endpoints/{id}/history/',
            params=params,
            expected_status=200,
            response_model=PaginatedEndpointListList,
        )

    def collectors_list(self, **params: Any) -> PaginatedCollectorListList:
        """List collectors"""
        return self._request(
            'GET',
            'collectors/',
            params=params,
            expected_status=200,
            response_model=PaginatedCollectorListList,
        )

    def collectors_get(self, id: str) -> CollectorDetail:
        """Get collector details"""
        id = self._path_param(id)
        return self._request(
            'GET',
            f'collectors/{id}/',
            expected_status=200,
            response_model=CollectorDetail,
        )

    def collectors_update(
        self, id: str, data: JsonMapping | None = None, **fields: Any
    ) -> CollectorDetail:
        """Update collector"""
        id = self._path_param(id)
        return self._request(
            'PATCH',
            f'collectors/{id}/',
            json=self._serialize_body(data, **fields),
            expected_status=200,
            response_model=CollectorDetail,
        )

    def collectors_delete(self, id: str) -> None:
        """Delete collector"""
        id = self._path_param(id)
        return self._request(
            'DELETE',
            f'collectors/{id}/',
            expected_status=204,
        )

    def collectors_heartbeat(
        self, data: JsonMapping | None = None, **fields: Any
    ) -> CollectorDetail:
        """Send an heartbeat"""
        return self._request(
            'POST',
            'collectors/heartbeat/',
            json=self._serialize_body(data, **fields),
            expected_status=200,
            response_model=CollectorDetail,
        )

    def credentials_list(self, **params: Any) -> PaginatedCredentialListList:
        """List credentials"""
        return self._request(
            'GET',
            'credentials/',
            params=params,
            expected_status=200,
            response_model=PaginatedCredentialListList,
        )

    def credentials_add(self, data: JsonMapping | None = None, **fields: Any) -> CredentialDetail:
        """Create credential"""
        return self._request(
            'POST',
            'credentials/',
            json=self._serialize_body(data, **fields),
            expected_status=201,
            response_model=CredentialDetail,
        )

    def credentials_get(self, id: str) -> CredentialDetail:
        """Get credential details"""
        id = self._path_param(id)
        return self._request(
            'GET',
            f'credentials/{id}/',
            expected_status=200,
            response_model=CredentialDetail,
        )

    def credentials_update(
        self, id: str, data: JsonMapping | None = None, **fields: Any
    ) -> CredentialDetail:
        """Update credential"""
        id = self._path_param(id)
        return self._request(
            'PATCH',
            f'credentials/{id}/',
            json=self._serialize_body(data, **fields),
            expected_status=200,
            response_model=CredentialDetail,
        )

    def credentials_delete(self, id: str) -> None:
        """Delete credential"""
        id = self._path_param(id)
        return self._request(
            'DELETE',
            f'credentials/{id}/',
            expected_status=204,
        )

    def devices_list(self, **params: Any) -> PaginatedDeviceListList:
        """List devices"""
        return self._request(
            'GET',
            'devices/',
            params=params,
            expected_status=200,
            response_model=PaginatedDeviceListList,
        )

    def devices_get(self, id: str, **params: Any) -> DeviceDetail:
        """Get device details"""
        id = self._path_param(id)
        return self._request(
            'GET',
            f'devices/{id}/',
            params=params,
            expected_status=200,
            response_model=DeviceDetail,
        )

    def devices_aggregation_member_state_reports_list(
        self, id: str
    ) -> list[AggregationMemberStateReport]:
        """List device aggregation member state reports"""
        id = self._path_param(id)
        return self._request(
            'GET',
            f'devices/{id}/aggregation_member_state_reports/',
            expected_status=200,
            response_model=list[AggregationMemberStateReport],
        )

    def devices_cache_sources_get(self, id: str, **params: Any) -> DeviceCacheSources:
        """Inspect current ARP, IPv6 ND, FDB and owned address sources"""
        id = self._path_param(id)
        return self._request(
            'GET',
            f'devices/{id}/cache-sources/',
            params=params,
            expected_status=200,
            response_model=DeviceCacheSources,
        )

    def devices_interfaces_list(self, id: str, **params: Any) -> PaginatedInterfaceListList:
        """List device interfaces"""
        id = self._path_param(id)
        return self._request(
            'GET',
            f'devices/{id}/interfaces/',
            params=params,
            expected_status=200,
            response_model=PaginatedInterfaceListList,
        )

    def devices_ip_forwarding_sources_list(
        self, id: str, **params: Any
    ) -> list[IPForwardingControl]:
        """Inspect current native IP forwarding controls"""
        id = self._path_param(id)
        return self._request(
            'GET',
            f'devices/{id}/ip-forwarding-sources/',
            params=params,
            expected_status=200,
            response_model=list[IPForwardingControl],
        )

    def devices_ipv6_sources_get(self, id: str, **params: Any) -> IPv6DeviceSources:
        """IPv6 sources of a device"""
        id = self._path_param(id)
        return self._request(
            'GET',
            f'devices/{id}/ipv6-sources/',
            params=params,
            expected_status=200,
            response_model=IPv6DeviceSources,
        )

    def devices_mtu_sources_get(self, id: str, **params: Any) -> MTUSourceInspection:
        """Inspect current native MTU sources"""
        id = self._path_param(id)
        return self._request(
            'GET',
            f'devices/{id}/mtu-sources/',
            params=params,
            expected_status=200,
            response_model=MTUSourceInspection,
        )

    def devices_multi_chassis_lag_forwarding_reports_list(
        self, id: str
    ) -> list[MultiChassisLAGForwardingReport]:
        """List device multi-chassis LAG forwarding reports"""
        id = self._path_param(id)
        return self._request(
            'GET',
            f'devices/{id}/multi_chassis_lag_forwarding_reports/',
            expected_status=200,
            response_model=list[MultiChassisLAGForwardingReport],
        )

    def devices_routes_list(self, id: str, **params: Any) -> PaginatedRouteEntryList:
        """List device routes"""
        id = self._path_param(id)
        return self._request(
            'GET',
            f'devices/{id}/routes/',
            params=params,
            expected_status=200,
            response_model=PaginatedRouteEntryList,
        )

    def devices_from_canonical_device_get(self, **params: Any) -> DeviceDetail:
        """Fetch a device from its canonical device and snapshot"""
        return self._request(
            'GET',
            'devices/from-canonical-device/',
            params=params,
            expected_status=200,
            response_model=DeviceDetail,
        )

    def discoveries_list(self, **params: Any) -> PaginatedDiscoveryRunDetailList:
        """List discovery runs"""
        return self._request(
            'GET',
            'discoveries/',
            params=params,
            expected_status=200,
            response_model=PaginatedDiscoveryRunDetailList,
        )

    def discoveries_add(self, data: JsonMapping | None = None, **fields: Any) -> DiscoveryRunDetail:
        """Create discovery run"""
        return self._request(
            'POST',
            'discoveries/',
            json=self._serialize_body(data, **fields),
            expected_status=201,
            response_model=DiscoveryRunDetail,
        )

    def discoveries_get(self, id: str) -> DiscoveryRunDetail:
        """Get discovery run details"""
        id = self._path_param(id)
        return self._request(
            'GET',
            f'discoveries/{id}/',
            expected_status=200,
            response_model=DiscoveryRunDetail,
        )

    def discoveries_cancel(self, id: str, data: JsonMapping | None = None, **fields: Any) -> None:
        """Cancel a discovery"""
        id = self._path_param(id)
        return self._request(
            'POST',
            f'discoveries/{id}/cancel/',
            json=self._serialize_body(data, **fields),
            expected_status=204,
        )

    def discoveries_close_add(
        self, id: str, data: JsonMapping | None = None, **fields: Any
    ) -> None:
        """Close a discovery"""
        id = self._path_param(id)
        return self._request(
            'POST',
            f'discoveries/{id}/close/',
            json=self._serialize_body(data, **fields),
            expected_status=204,
        )

    def discoveries_devices_list(self, id: str, **params: Any) -> PaginatedDiscoveryDeviceList:
        """Get devices"""
        id = self._path_param(id)
        return self._request(
            'GET',
            f'discoveries/{id}/devices/',
            params=params,
            expected_status=200,
            response_model=PaginatedDiscoveryDeviceList,
        )

    def discoveries_jobs_list(self, id: str, **params: Any) -> PaginatedDiscoveryJobDetailList:
        """Get jobs"""
        id = self._path_param(id)
        return self._request(
            'GET',
            f'discoveries/{id}/jobs/',
            params=params,
            expected_status=200,
            response_model=PaginatedDiscoveryJobDetailList,
        )

    def discoveries_rerun_add(
        self, id: str, data: JsonMapping | None = None, **fields: Any
    ) -> DiscoveryRunDetail:
        """Run some devices again"""
        id = self._path_param(id)
        return self._request(
            'POST',
            f'discoveries/{id}/rerun/',
            json=self._serialize_body(data, **fields),
            expected_status=200,
            response_model=DiscoveryRunDetail,
        )

    def discovery_jobs_complete(
        self, id: str, claim_token: str, data: JsonMapping | None = None, **fields: Any
    ) -> None:
        """Close a job"""
        id = self._path_param(id)
        headers = {'X-Claim-Token': claim_token}
        return self._request(
            'POST',
            f'discovery-jobs/{id}/complete/',
            headers=headers,
            json=self._serialize_body(data, **fields),
            expected_status=204,
        )

    def discovery_jobs_logs(self, id: str, **params: Any) -> PaginatedRawOutputListList:
        """Get logs"""
        id = self._path_param(id)
        return self._request(
            'GET',
            f'discovery-jobs/{id}/logs/',
            params=params,
            expected_status=200,
            response_model=PaginatedRawOutputListList,
        )

    def discovery_jobs_push_discovered_device(
        self, id: str, claim_token: str, data: JsonMapping | None = None, **fields: Any
    ) -> DiscoveryJobStatus:
        """Push a discovered device"""
        id = self._path_param(id)
        headers = {'X-Claim-Token': claim_token}
        return self._request(
            'POST',
            f'discovery-jobs/{id}/push-discovered-device/',
            headers=headers,
            json=self._serialize_body(data, **fields),
            expected_status=200,
            response_model=DiscoveryJobStatus,
        )

    def discovery_jobs_claim(
        self, data: JsonMapping | None = None, **fields: Any
    ) -> DiscoveryJobClaim | None:
        """Claim a job"""
        return self._request(
            'POST',
            'discovery-jobs/claim/',
            json=self._serialize_body(data, **fields),
            expected_status=[200, 204],
            response_model=DiscoveryJobClaim | None,
        )

    def discovery_schedules_list(self, **params: Any) -> PaginatedDiscoveryScheduleList:
        """List the discovery schedules"""
        return self._request(
            'GET',
            'discovery-schedules/',
            params=params,
            expected_status=200,
            response_model=PaginatedDiscoveryScheduleList,
        )

    def discovery_schedules_add(
        self, data: JsonMapping | None = None, **fields: Any
    ) -> DiscoverySchedule:
        """Create a discovery schedule"""
        return self._request(
            'POST',
            'discovery-schedules/',
            json=self._serialize_body(data, **fields),
            expected_status=201,
            response_model=DiscoverySchedule,
        )

    def discovery_schedules_get(self, id: str) -> DiscoverySchedule:
        """Read a discovery schedule"""
        id = self._path_param(id)
        return self._request(
            'GET',
            f'discovery-schedules/{id}/',
            expected_status=200,
            response_model=DiscoverySchedule,
        )

    def discovery_schedules_update(
        self, id: str, data: JsonMapping | None = None, **fields: Any
    ) -> DiscoverySchedule:
        """Update a discovery schedule"""
        id = self._path_param(id)
        return self._request(
            'PATCH',
            f'discovery-schedules/{id}/',
            json=self._serialize_body(data, **fields),
            expected_status=200,
            response_model=DiscoverySchedule,
        )

    def discovery_schedules_delete(self, id: str) -> None:
        """Delete a discovery schedule"""
        id = self._path_param(id)
        return self._request(
            'DELETE',
            f'discovery-schedules/{id}/',
            expected_status=204,
        )

    def endpoints_list(self, **params: Any) -> PaginatedEndpointListList:
        """List endpoints"""
        return self._request(
            'GET',
            'endpoints/',
            params=params,
            expected_status=200,
            response_model=PaginatedEndpointListList,
        )

    def endpoints_get(self, id: str) -> EndpointDetail:
        """Get endpoint details"""
        id = self._path_param(id)
        return self._request(
            'GET',
            f'endpoints/{id}/',
            expected_status=200,
            response_model=EndpointDetail,
        )

    def endpoints_by_device_list(self, device_id: str, **params: Any) -> PaginatedEndpointListList:
        """Get endpoints by device"""
        device_id = self._path_param(device_id)
        return self._request(
            'GET',
            f'endpoints/by-device/{device_id}/',
            params=params,
            expected_status=200,
            response_model=PaginatedEndpointListList,
        )

    def endpoints_search_list(self, **params: Any) -> PaginatedEndpointListList:
        """Search endpoints"""
        return self._request(
            'GET',
            'endpoints/search/',
            params=params,
            expected_status=200,
            response_model=PaginatedEndpointListList,
        )

    def interfaces_list(self, **params: Any) -> PaginatedInterfaceListList:
        """List interfaces"""
        return self._request(
            'GET',
            'interfaces/',
            params=params,
            expected_status=200,
            response_model=PaginatedInterfaceListList,
        )

    def interfaces_get(self, id: str) -> InterfaceDetail:
        """Get interface details"""
        id = self._path_param(id)
        return self._request(
            'GET',
            f'interfaces/{id}/',
            expected_status=200,
            response_model=InterfaceDetail,
        )

    def interfaces_effective_l2_forwarding_reports_list(
        self, id: str
    ) -> list[EffectiveL2Forwarding]:
        """Effective Layer 2 forwarding by VLAN"""
        id = self._path_param(id)
        return self._request(
            'GET',
            f'interfaces/{id}/effective_l2_forwarding_reports/',
            expected_status=200,
            response_model=list[EffectiveL2Forwarding],
        )

    def interfaces_ip_forwarding_sources_list(
        self, id: str, **params: Any
    ) -> list[IPForwardingControl]:
        """Inspect current native IP forwarding controls"""
        id = self._path_param(id)
        return self._request(
            'GET',
            f'interfaces/{id}/ip-forwarding-sources/',
            params=params,
            expected_status=200,
            response_model=list[IPForwardingControl],
        )

    def interfaces_mtu_sources_get(self, id: str, **params: Any) -> MTUSourceInspection:
        """Inspect current native MTU sources"""
        id = self._path_param(id)
        return self._request(
            'GET',
            f'interfaces/{id}/mtu-sources/',
            params=params,
            expected_status=200,
            response_model=MTUSourceInspection,
        )

    def interfaces_multi_chassis_lag_forwarding_reports_list(
        self, id: str
    ) -> list[MultiChassisLAGForwardingReport]:
        """Interface multi-chassis LAG forwarding reports"""
        id = self._path_param(id)
        return self._request(
            'GET',
            f'interfaces/{id}/multi_chassis_lag_forwarding_reports/',
            expected_status=200,
            response_model=list[MultiChassisLAGForwardingReport],
        )

    def interfaces_vlan_forwarding_reports_list(
        self, id: str
    ) -> list[InterfaceVLANForwardingReport]:
        """Interface VLAN forwarding reports"""
        id = self._path_param(id)
        return self._request(
            'GET',
            f'interfaces/{id}/vlan_forwarding_reports/',
            expected_status=200,
            response_model=list[InterfaceVLANForwardingReport],
        )

    def ip_addresses_list(self, **params: Any) -> PaginatedIPAddressList:
        """List IP addresses"""
        return self._request(
            'GET',
            'ip-addresses/',
            params=params,
            expected_status=200,
            response_model=PaginatedIPAddressList,
        )

    def ip_addresses_get(self, id: str) -> IPAddress:
        """Get IP address details"""
        id = self._path_param(id)
        return self._request(
            'GET',
            f'ip-addresses/{id}/',
            expected_status=200,
            response_model=IPAddress,
        )

    def logs_list(self, **params: Any) -> PaginatedLogRecordDetailList:
        """List logs"""
        return self._request(
            'GET',
            'logs/',
            params=params,
            expected_status=200,
            response_model=PaginatedLogRecordDetailList,
        )

    def logs_get(self, id: str) -> LogRecordDetail:
        """Get log details"""
        id = self._path_param(id)
        return self._request(
            'GET',
            f'logs/{id}/',
            expected_status=200,
            response_model=LogRecordDetail,
        )

    def mac_entries_list(self, **params: Any) -> PaginatedMACEntryList:
        """List MAC addresses"""
        return self._request(
            'GET',
            'mac-entries/',
            params=params,
            expected_status=200,
            response_model=PaginatedMACEntryList,
        )

    def mac_entries_get(self, id: str) -> MACEntry:
        """Get MAC address details"""
        id = self._path_param(id)
        return self._request(
            'GET',
            f'mac-entries/{id}/',
            expected_status=200,
            response_model=MACEntry,
        )

    def routes_list(self, **params: Any) -> PaginatedRouteEntryList:
        """List route entries"""
        return self._request(
            'GET',
            'routes/',
            params=params,
            expected_status=200,
            response_model=PaginatedRouteEntryList,
        )

    def routes_get(self, id: str) -> RouteEntry:
        """Get route entry details"""
        id = self._path_param(id)
        return self._request(
            'GET',
            f'routes/{id}/',
            expected_status=200,
            response_model=RouteEntry,
        )

    def routes_lookup_get(self, **params: Any) -> RouteLookupResponse:
        """Longest-prefix match in one forwarding context"""
        return self._request(
            'GET',
            'routes/lookup/',
            params=params,
            expected_status=200,
            response_model=RouteLookupResponse,
        )

    def sites_list(self, **params: Any) -> PaginatedSiteListList:
        """List sites"""
        return self._request(
            'GET',
            'sites/',
            params=params,
            expected_status=200,
            response_model=PaginatedSiteListList,
        )

    def sites_add(self, data: JsonMapping | None = None, **fields: Any) -> SiteDetail:
        """Create site"""
        return self._request(
            'POST',
            'sites/',
            json=self._serialize_body(data, **fields),
            expected_status=201,
            response_model=SiteDetail,
        )

    def sites_get(self, id: str) -> SiteDetail:
        """Get site details"""
        id = self._path_param(id)
        return self._request(
            'GET',
            f'sites/{id}/',
            expected_status=200,
            response_model=SiteDetail,
        )

    def sites_update(self, id: str, data: JsonMapping | None = None, **fields: Any) -> SiteDetail:
        """Update site"""
        id = self._path_param(id)
        return self._request(
            'PATCH',
            f'sites/{id}/',
            json=self._serialize_body(data, **fields),
            expected_status=200,
            response_model=SiteDetail,
        )

    def sites_delete(self, id: str) -> None:
        """Delete site"""
        id = self._path_param(id)
        return self._request(
            'DELETE',
            f'sites/{id}/',
            expected_status=204,
        )

    def sites_child_sites_list(self, id: str, **params: Any) -> PaginatedSiteListList:
        """Get child sites"""
        id = self._path_param(id)
        return self._request(
            'GET',
            f'sites/{id}/child-sites/',
            params=params,
            expected_status=200,
            response_model=PaginatedSiteListList,
        )

    def snapshots_list(self, **params: Any) -> PaginatedSnapshotListList:
        """List snapshots"""
        return self._request(
            'GET',
            'snapshots/',
            params=params,
            expected_status=200,
            response_model=PaginatedSnapshotListList,
        )

    def snapshots_get(self, id: str) -> SnapshotDetail:
        """Get snapshot details"""
        id = self._path_param(id)
        return self._request(
            'GET',
            f'snapshots/{id}/',
            expected_status=200,
            response_model=SnapshotDetail,
        )

    def snapshots_update(
        self, id: str, data: JsonMapping | None = None, **fields: Any
    ) -> SnapshotDetail:
        """Update snapshot"""
        id = self._path_param(id)
        return self._request(
            'PATCH',
            f'snapshots/{id}/',
            json=self._serialize_body(data, **fields),
            expected_status=200,
            response_model=SnapshotDetail,
        )

    def snapshots_delete(self, id: str) -> None:
        """Delete snapshot"""
        id = self._path_param(id)
        return self._request(
            'DELETE',
            f'snapshots/{id}/',
            expected_status=204,
        )

    def snapshots_pin(
        self, id: str, data: JsonMapping | None = None, **fields: Any
    ) -> SnapshotDetail:
        """Pin snapshot"""
        id = self._path_param(id)
        return self._request(
            'POST',
            f'snapshots/{id}/pin/',
            json=self._serialize_body(data, **fields),
            expected_status=200,
            response_model=SnapshotDetail,
        )

    def snapshots_stats(self, id: str) -> SnapshotStats:
        """Get snapshot statistics"""
        id = self._path_param(id)
        return self._request(
            'GET',
            f'snapshots/{id}/stats/',
            expected_status=200,
            response_model=SnapshotStats,
        )

    def snapshots_unpin(
        self, id: str, data: JsonMapping | None = None, **fields: Any
    ) -> SnapshotDetail:
        """Unpin snapshot"""
        id = self._path_param(id)
        return self._request(
            'POST',
            f'snapshots/{id}/unpin/',
            json=self._serialize_body(data, **fields),
            expected_status=200,
            response_model=SnapshotDetail,
        )

    def snapshots_latest(self) -> SnapshotDetail | None:
        """Latest snapshot"""
        return self._request(
            'GET',
            'snapshots/latest/',
            expected_status=[200, 204],
            response_model=SnapshotDetail | None,
        )

    def tenants_list(self, **params: Any) -> PaginatedTenantListList:
        """List tenants"""
        return self._request(
            'GET',
            'tenants/',
            params=params,
            expected_status=200,
            response_model=PaginatedTenantListList,
        )

    def tenants_add(self, data: JsonMapping | None = None, **fields: Any) -> TenantDetail:
        """Create tenant"""
        return self._request(
            'POST',
            'tenants/',
            json=self._serialize_body(data, **fields),
            expected_status=201,
            response_model=TenantDetail,
        )

    def tenants_get(self, id: str) -> TenantDetail:
        """Get tenant details"""
        id = self._path_param(id)
        return self._request(
            'GET',
            f'tenants/{id}/',
            expected_status=200,
            response_model=TenantDetail,
        )

    def tenants_update(
        self, id: str, data: JsonMapping | None = None, **fields: Any
    ) -> TenantDetail:
        """Update tenant"""
        id = self._path_param(id)
        return self._request(
            'PATCH',
            f'tenants/{id}/',
            json=self._serialize_body(data, **fields),
            expected_status=200,
            response_model=TenantDetail,
        )

    def tenants_delete(self, id: str) -> None:
        """Delete tenant"""
        id = self._path_param(id)
        return self._request(
            'DELETE',
            f'tenants/{id}/',
            expected_status=204,
        )

    def tenants_current(self) -> TenantDetail:
        """Get current user's tenant details"""
        return self._request(
            'GET',
            'tenants/current/',
            expected_status=200,
            response_model=TenantDetail,
        )

    def tokens_add(self, data: JsonMapping | None = None, **fields: Any) -> AuthToken:
        """Get the API token for a username and password"""
        return self._request(
            'POST',
            'tokens/',
            json=self._serialize_body(data, **fields),
            expected_status=200,
            response_model=AuthToken,
        )

    def topology_list(self, **params: Any) -> TopologyProjection:
        """Get the active Topology Projection"""
        return self._request(
            'GET',
            'topology/',
            params=params,
            expected_status=200,
            response_model=TopologyProjection,
        )

    def topology_build_add(self, data: JsonMapping | None = None, **fields: Any) -> TopologyBuild:
        """Trigger a Topology Projection (re)build"""
        return self._request(
            'POST',
            'topology/build/',
            json=self._serialize_body(data, **fields),
            expected_status=202,
            response_model=TopologyBuild,
        )

    def topology_findings_list(self, **params: Any) -> list[TopologyFinding]:
        """Inspect active typed Topology findings"""
        return self._request(
            'GET',
            'topology/findings/',
            params=params,
            expected_status=200,
            response_model=list[TopologyFinding],
        )

    def topology_findings_get(self, finding_id: str, **params: Any) -> TopologyFinding:
        """Inspect one typed Topology finding"""
        finding_id = self._path_param(finding_id)
        return self._request(
            'GET',
            f'topology/findings/{finding_id}/',
            params=params,
            expected_status=200,
            response_model=TopologyFinding,
        )

    def topology_nodes_get(self, node_id: str, **params: Any) -> TopologyNodeDetail:
        """Inspect one Topology Node"""
        node_id = self._path_param(node_id)
        return self._request(
            'GET',
            f'topology/nodes/{node_id}/',
            params=params,
            expected_status=200,
            response_model=TopologyNodeDetail,
        )

    def topology_nodes_effective_mtu_get(
        self, node_id: str, **params: Any
    ) -> EffectiveMTUInspection:
        """Inspect scoped Effective MTU in the active Topology Projection"""
        node_id = self._path_param(node_id)
        return self._request(
            'GET',
            f'topology/nodes/{node_id}/effective-mtu/',
            params=params,
            expected_status=200,
            response_model=EffectiveMTUInspection,
        )

    def topology_nodes_glbp_sources_list(self, node_id: str, **params: Any) -> list[GLBPGroup]:
        """Inspect winning native GLBP sources for a Device"""
        node_id = self._path_param(node_id)
        return self._request(
            'GET',
            f'topology/nodes/{node_id}/glbp-sources/',
            params=params,
            expected_status=200,
            response_model=list[GLBPGroup],
        )

    def topology_nodes_hsrp_sources_list(self, node_id: str, **params: Any) -> list[HSRPGroup]:
        """Inspect winning native HSRP sources for a Device"""
        node_id = self._path_param(node_id)
        return self._request(
            'GET',
            f'topology/nodes/{node_id}/hsrp-sources/',
            params=params,
            expected_status=200,
            response_model=list[HSRPGroup],
        )

    def topology_nodes_ip_forwarding_get(
        self, node_id: str, **params: Any
    ) -> IPForwardingInspection:
        """Inspect IP Forwarding Enablement in the active Topology Projection"""
        node_id = self._path_param(node_id)
        return self._request(
            'GET',
            f'topology/nodes/{node_id}/ip-forwarding/',
            params=params,
            expected_status=200,
            response_model=IPForwardingInspection,
        )

    def topology_nodes_l2_paths_get(
        self, node_id: str, **params: Any
    ) -> BroadcastDomainPathInspection:
        """Inspect supported Broadcast Domain crossings"""
        node_id = self._path_param(node_id)
        return self._request(
            'GET',
            f'topology/nodes/{node_id}/l2-paths/',
            params=params,
            expected_status=200,
            response_model=BroadcastDomainPathInspection,
        )

    def topology_nodes_subnet_sources_get(
        self, node_id: str, **params: Any
    ) -> SubnetSourceInspection:
        """Inspect Subnet source addresses and Interface state reports"""
        node_id = self._path_param(node_id)
        return self._request(
            'GET',
            f'topology/nodes/{node_id}/subnet-sources/',
            params=params,
            expected_status=200,
            response_model=SubnetSourceInspection,
        )

    def topology_nodes_vrrp_sources_list(self, node_id: str, **params: Any) -> list[VRRPGroup]:
        """Inspect winning native VRRP sources for a Device"""
        node_id = self._path_param(node_id)
        return self._request(
            'GET',
            f'topology/nodes/{node_id}/vrrp-sources/',
            params=params,
            expected_status=200,
            response_model=list[VRRPGroup],
        )

    def topology_relationships_get(
        self, relationship_id: str, **params: Any
    ) -> TopologyRelationshipDetail:
        """Inspect one Topology Relationship"""
        relationship_id = self._path_param(relationship_id)
        return self._request(
            'GET',
            f'topology/relationships/{relationship_id}/',
            params=params,
            expected_status=200,
            response_model=TopologyRelationshipDetail,
        )

    def users_list(self, **params: Any) -> PaginatedUserListList:
        """List users"""
        return self._request(
            'GET',
            'users/',
            params=params,
            expected_status=200,
            response_model=PaginatedUserListList,
        )

    def users_add(self, data: JsonMapping | None = None, **fields: Any) -> UserDetail:
        """Create user"""
        return self._request(
            'POST',
            'users/',
            json=self._serialize_body(data, **fields),
            expected_status=201,
            response_model=UserDetail,
        )

    def users_get(self, id: str) -> UserDetail:
        """Get user details"""
        id = self._path_param(id)
        return self._request(
            'GET',
            f'users/{id}/',
            expected_status=200,
            response_model=UserDetail,
        )

    def users_update(self, id: str, data: JsonMapping | None = None, **fields: Any) -> UserDetail:
        """Update user"""
        id = self._path_param(id)
        return self._request(
            'PATCH',
            f'users/{id}/',
            json=self._serialize_body(data, **fields),
            expected_status=200,
            response_model=UserDetail,
        )

    def users_delete(self, id: str) -> None:
        """Delete user"""
        id = self._path_param(id)
        return self._request(
            'DELETE',
            f'users/{id}/',
            expected_status=204,
        )

    def users_current_get(self) -> UserDetail:
        """Get current user's details"""
        return self._request(
            'GET',
            'users/current/',
            expected_status=200,
            response_model=UserDetail,
        )

    def users_current_update(self, data: JsonMapping | None = None, **fields: Any) -> UserDetail:
        """Update current user's details"""
        return self._request(
            'PATCH',
            'users/current/',
            json=self._serialize_body(data, **fields),
            expected_status=200,
            response_model=UserDetail,
        )

    def vlans_list(self, **params: Any) -> PaginatedVLANList:
        """List VLANs"""
        return self._request(
            'GET',
            'vlans/',
            params=params,
            expected_status=200,
            response_model=PaginatedVLANList,
        )

    def vlans_get(self, id: str) -> VLAN:
        """Get VLAN details"""
        id = self._path_param(id)
        return self._request(
            'GET',
            f'vlans/{id}/',
            expected_status=200,
            response_model=VLAN,
        )

    def vrfs_list(self, **params: Any) -> PaginatedVRFList:
        """List VRFs"""
        return self._request(
            'GET',
            'vrfs/',
            params=params,
            expected_status=200,
            response_model=PaginatedVRFList,
        )

    def vrfs_get(self, id: str) -> VRFDetail:
        """Get VRF details"""
        id = self._path_param(id)
        return self._request(
            'GET',
            f'vrfs/{id}/',
            expected_status=200,
            response_model=VRFDetail,
        )

    def vrfs_ip_forwarding_sources_list(self, id: str, **params: Any) -> list[IPForwardingControl]:
        """Inspect current native IP forwarding controls"""
        id = self._path_param(id)
        return self._request(
            'GET',
            f'vrfs/{id}/ip-forwarding-sources/',
            params=params,
            expected_status=200,
            response_model=list[IPForwardingControl],
        )
