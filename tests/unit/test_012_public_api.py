"""Structure checks for the public interface."""

import netdoc_sdk


def test_every_exported_name_exists():
    assert all(hasattr(netdoc_sdk, name) for name in netdoc_sdk.__all__)


def test_both_clients_are_exported():
    assert {'NetDocClient', 'NetDocSyncClient'} <= set(netdoc_sdk.__all__)
