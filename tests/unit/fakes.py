"""Constants and fake responses shared by the unit tests."""

import httpx2 as httpx

BASE = 'http://fake-netdoc'
TOKEN = 'test-token-abc'


def page(*results):
    """Response of a list endpoint."""
    return httpx.Response(
        200, json={'count': len(results), 'next': None, 'previous': None, 'results': list(results)}
    )
