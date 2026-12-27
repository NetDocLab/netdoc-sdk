import pytest
from apps.core.models import Tenant
from asgiref.sync import sync_to_async

from netdoc_sdk.client import NetDocClient
from netdoc_sdk.exceptions import AuthenticationError


@pytest.mark.django_db
class TestAuthentication:
    @pytest.mark.django_db(transaction=True)
    async def test_unauthenticated_user(self, live_server):
        client = NetDocClient(base_url=live_server.url, token='invalid')
        with pytest.raises(AuthenticationError):
            await client.sites_list()

    @pytest.mark.django_db(transaction=True)
    async def test_admin_client_by_password(self, admin_client_by_password):
        await admin_client_by_password.sites_list()

    @pytest.mark.django_db(transaction=True)
    async def test_superuser_impersonating(self, superuser_client, live_server):
        tenant = await sync_to_async(Tenant.objects.create)(name='test-tenant')

        client = NetDocClient(
            base_url=live_server.url, token=superuser_client.token, tenant_id=str(tenant.id)
        )
        assert (await client.tenants_current()).name == 'test-tenant'
