"""Shared Pydantic models for the public NetDoc API contracts."""

import logging
import os
from typing import Any

from pydantic import (
    BaseModel,
    ConfigDict,
    SecretStr,
    SerializationInfo,
    SerializerFunctionWrapHandler,
    field_serializer,
    model_validator,
)

_STRICT_EXTRA = os.getenv('SDK_STRICT', '').lower() in ('1', 'true', 'yes', 'on')

logger = logging.getLogger('netdoc_sdk')

# Serialization context that reveals SecretStr values, used only for request bodies
SEND_CONTEXT = 'send'

# Fields the SDK and its users read as plain values, but that repr() must not show.
# A job claim carries the device passwords in 'inventory' and 'credentials'.
_HIDDEN_IN_REPR = ('token', 'claim_token', 'inventory', 'credentials')


class APIModel(BaseModel):
    """Base model that tolerates additional API fields and logs them."""

    model_config = ConfigDict(
        extra='forbid' if _STRICT_EXTRA else 'ignore',
        # Validation errors end up in logs: they must not quote passwords or tokens
        hide_input_in_errors=True,
    )

    @model_validator(mode='before')
    @classmethod
    def _warn_extra_fields(cls, values: Any) -> Any:
        """Log the response fields the model does not know."""
        if isinstance(values, dict):
            known = cls.model_fields.keys()
            for key in values:
                if key not in known:
                    logger.warning(
                        'Unexpected field %r in %s response; the SDK may be outdated',
                        key,
                        cls.__name__,
                    )
        return values

    @field_serializer('*', mode='wrap', when_used='json')
    def _reveal_secrets(
        self, value: Any, handler: SerializerFunctionWrapHandler, info: SerializationInfo
    ) -> Any:
        """Serialize secrets in clear only for request bodies."""
        if isinstance(value, SecretStr) and info.context == SEND_CONTEXT:
            return value.get_secret_value()
        return handler(value)

    def __repr_args__(self) -> list[tuple[str | None, Any]]:
        """Leave the sensitive fields out of repr()."""
        return [(k, v) for k, v in super().__repr_args__() if k not in _HIDDEN_IN_REPR]
