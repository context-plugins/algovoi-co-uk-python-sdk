from __future__ import annotations

from dataclasses import dataclass
from typing import Final, TypeAlias

from ..core import ErrorMapper, RawError, decode_json
from ..models.http_validation_error import HttpValidationError

CreateAuthorityEndpointV1RecurringAuthoritiesPostErrorBody: TypeAlias = HttpValidationError | RawError


@dataclass(frozen=True, slots=True)
class _CreateAuthorityEndpointV1RecurringAuthoritiesPostError:
    def map(self, status_code: int, content: bytes) -> CreateAuthorityEndpointV1RecurringAuthoritiesPostErrorBody:
        match status_code:
            case 422:
                return decode_json[HttpValidationError](content)
            case _:
                return RawError(status_code, content)


create_authority_endpoint_v1_recurring_authorities_post_error_mapper: Final[
    ErrorMapper[CreateAuthorityEndpointV1RecurringAuthoritiesPostErrorBody]
] = _CreateAuthorityEndpointV1RecurringAuthoritiesPostError()
