"""HTTP errors from the real backend, and pagination."""

import pytest
from apps.inventory.models import Site

from netdoc_sdk.exceptions import NotFoundError, ValidationError

pytestmark = pytest.mark.django_db(transaction=True, databases='__all__')


def test_missing_resource(admin):
    """An unknown id raises NotFoundError with a detail."""
    with pytest.raises(NotFoundError) as exc:
        admin.sites_get('00000000-0000-0000-0000-000000000000')
    assert exc.value.status_code == 404
    assert exc.value.detail


def test_invalid_data_is_reported_by_field(admin):
    """A refused write names the field and stores nothing."""
    existing = Site.objects.unfiltered().count()
    with pytest.raises(ValidationError) as exc:
        admin.sites_add(name='')
    # The backend nests the field errors under 'detail'
    assert 'name' in exc.value.detail
    assert exc.value.errors == {'detail': exc.value.detail}
    assert Site.objects.unfiltered().count() == existing


def test_pages(admin):
    """Pages do not overlap and a page out of range is not found."""
    for name in ('site-a', 'site-b', 'site-c'):
        admin.sites_add(name=name)
    total = Site.objects.unfiltered().count()

    first = admin.sites_list(page_size=2)
    second = admin.sites_list(page=2, page_size=2)

    assert first.count == second.count == total
    assert first.next and not first.previous
    assert second.previous
    assert not {site.id for site in first.results} & {site.id for site in second.results}
    with pytest.raises(NotFoundError):
        admin.sites_list(page=99)
