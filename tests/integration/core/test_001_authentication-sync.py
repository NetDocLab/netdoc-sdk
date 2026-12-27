import pytest
from apps.core.models import Tenant

from netdoc_sdk.client import NetDocSyncClient as NetDocClient
from netdoc_sdk.exceptions import AuthenticationError


@pytest.mark.django_db
class TestAuthenticationSyncClient:
    @pytest.mark.django_db(transaction=True)
    def test_unauthenticated_user(self, live_server):
        client = NetDocClient(base_url=live_server.url, token='invalid')
        with pytest.raises(AuthenticationError):
            client.sites_list()

    @pytest.mark.django_db(transaction=True)
    def test_admin_client_by_password(self, admin_sync_client_by_password):
        admin_sync_client_by_password.sites_list()

    @pytest.mark.django_db(transaction=True)
    def test_superuser_impersonating(self, superuser_sync_client, live_server):
        tenant = Tenant.objects.create(name='test-tenant')

        client = NetDocClient(
            base_url=live_server.url, token=superuser_sync_client.token, tenant_id=str(tenant.id)
        )
        assert client.tenants_current().name == 'test-tenant'
