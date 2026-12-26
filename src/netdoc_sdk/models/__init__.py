"""Pydantic models for the NetDoc API contracts.

Modules:
    - core: the ``APIModel`` base class
    - _generated_models: request and response models generated from openapi.yaml

Unknown response fields are ignored and logged. Set the ``SDK_STRICT``
environment variable to reject them instead.
"""
