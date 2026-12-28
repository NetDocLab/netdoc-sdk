"""Token and username/password authentication, and the tenant header."""

import pytest
from conftest import PASSWORD
from rest_framework.authtoken.models import Token

from netdoc_sdk.exceptions import (
    AuthenticationError,
    ConnectionError,
    PermissionDeniedError,
    ValidationError,
)

pytestmark = pytest.mark.django_db(transaction=True, databases='__all__')


def test_token_authentication(admin):
    """A token identifies its user."""
    assert admin.users_current_get().username == 'admin-tenant-a'


def test_password_authentication(create_user, client_factory, live_server):
    """Logging in returns the token of the user."""
    user = create_user('admin')
    client = client_factory.from_credentials(live_server.url, user.username, PASSWORD)

    assert client.token == Token.objects.get(user=user).key
    assert client.users_current_get().username == user.username
    # Asking again returns the same token
    assert client.tokens_add(username=user.username, password=PASSWORD).token == client.token


def test_wrong_password_is_rejected(create_user, client_factory, live_server):
    """A wrong password creates no token."""
    user = create_user('admin')
    with pytest.raises(ValidationError):
        client_factory.from_credentials(live_server.url, user.username, 'wrong-password')
    assert not Token.objects.filter(user=user).exists()


@pytest.mark.parametrize('token', ['invalid', None])
def test_invalid_or_missing_token(client_factory, live_server, db, token):
    """Requests without a valid token are refused."""
    with pytest.raises(AuthenticationError):
        client_factory(live_server.url, token).sites_list()


def test_disabled_user_is_rejected(admin):
    """The token of a disabled user stops working."""
    user = Token.objects.get(key=admin.token).user
    user.is_active = False
    user.save()
    with pytest.raises(AuthenticationError):
        admin.sites_list()


def test_superuser_selects_a_tenant(client_as, tenant):
    """A superuser picks the tenant with the header."""
    client = client_as('superuser', tenant_id=str(tenant.id))
    assert client.tenants_current().name == tenant.name


def test_superuser_without_tenant_cannot_read_tenant_data(client_as):
    """Tenant data needs a tenant."""
    with pytest.raises(PermissionDeniedError):
        client_as('superuser').sites_list()


def test_tenant_header_is_refused_to_tenant_users(client_as, tenant):
    """Only a superuser may send the header."""
    with pytest.raises(PermissionDeniedError):
        client_as('admin', tenant_id=str(tenant.id)).sites_list()


def test_unreachable_backend(client_factory):
    # Port 1 is reserved and nothing listens on it
    """A refused connection raises the SDK ConnectionError."""
    with pytest.raises(ConnectionError):
        client_factory('http://127.0.0.1:1', 'token').sites_list()
