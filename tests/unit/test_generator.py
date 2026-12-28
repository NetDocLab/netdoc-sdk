"""update_data.py, run on a minimal specification."""

import pytest
import yaml

import update_data


def _ref(name):
    """Return a JSON response referring to a schema."""
    return {'content': {'application/json': {'schema': {'$ref': f'#/components/schemas/{name}'}}}}


SPEC = {
    'paths': {
        '/api/v1/things/{id}/': {
            'get': {
                'operationId': 'things_retrieve',
                'summary': 'Read a thing',
                'responses': {'200': _ref('Thing')},
            },
            'delete': {'operationId': 'things_destroy', 'responses': {'204': {}}},
        },
        '/api/v1/things/claim/': {
            'post': {
                'operationId': 'things_claim_create',
                'parameters': [{'in': 'header', 'name': 'X-Claim-Token', 'required': True}],
                'responses': {'200': _ref('Thing'), '204': {}},
            }
        },
    }
}


@pytest.mark.parametrize(
    ('operation_id', 'method'),
    [
        ('things_create', 'things_add'),
        ('things_partial_update', 'things_update'),
        ('things_retrieve', 'things_get'),
        ('things_destroy', 'things_delete'),
        ('things_list', 'things_list'),
        ('snapshots_pin_create', 'snapshots_pin'),
    ],
)
def test_method_names(operation_id, method):
    """Operation ids are renamed to the SDK conventions."""
    assert update_data._normalize_operation_id(operation_id) == method


def test_endpoints_are_generated(tmp_path, monkeypatch):
    """The emitted module compiles and has the expected methods."""
    spec, output = tmp_path / 'openapi.yaml', tmp_path / 'endpoints.py'
    spec.write_text(yaml.safe_dump(SPEC))
    monkeypatch.setattr(update_data, 'OPENAPI_PATH', spec)
    monkeypatch.setattr(update_data, 'ENDPOINTS_OUTPUT', output)
    monkeypatch.setattr(update_data, 'REPO_ROOT', tmp_path)

    update_data.generate_endpoints()
    source = output.read_text()

    compile(source, str(output), 'exec')
    assert 'def things_get(self, id: str) -> Thing:' in source
    assert 'def things_delete(self, id: str) -> None:' in source
    assert 'def things_claim_add(self, claim_token: str, data:' in source
    assert '-> Thing | None:' in source
    assert "headers = {'X-Claim-Token': claim_token}" in source
    assert 'expected_status=[200, 204],' in source
