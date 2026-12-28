"""Structure checks for the public interface."""

import netdoc_sdk


def test_every_exported_name_exists():
    """`__all__` lists only existing names."""
    assert all(hasattr(netdoc_sdk, name) for name in netdoc_sdk.__all__)


def test_both_clients_are_exported():
    """Both clients are public."""
    assert {'NetDocClient', 'NetDocSyncClient'} <= set(netdoc_sdk.__all__)
