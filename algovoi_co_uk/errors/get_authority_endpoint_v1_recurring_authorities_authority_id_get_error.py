from __future__ import annotations

from dataclasses import dataclass
from typing import Final, TypeAlias

from ..core import ErrorMapper, RawError, decode_json
from ..models.http_validation_error import HttpValidationError

GetAuthorityEndpointV1RecurringAuthoritiesAuthorityIdGetErrorBody: TypeAlias = HttpValidationError | RawError


@dataclass(frozen=True, slots=True)
class _GetAuthorityEndpointV1RecurringAuthoritiesAuthorityIdGetError:
    def map(
        self, status_code: int, content: bytes
    ) -> GetAuthorityEndpointV1RecurringAuthoritiesAuthorityIdGetErrorBody:
        match status_code:
            case 422:
                return decode_json[HttpValidationError](content)
            case _:
                return RawError(status_code, content)


get_authority_endpoint_v1_recurring_authorities_authority_id_get_error_mapper: Final[
    ErrorMapper[GetAuthorityEndpointV1RecurringAuthoritiesAuthorityIdGetErrorBody]
] = _GetAuthorityEndpointV1RecurringAuthoritiesAuthorityIdGetError()
