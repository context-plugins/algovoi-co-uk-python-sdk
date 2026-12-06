from __future__ import annotations

from dataclasses import dataclass
from typing import Final, TypeAlias

from ..core import ErrorMapper, RawError, decode_json
from ..models.http_validation_error import HttpValidationError

ListAuthoritiesEndpointV1RecurringAuthoritiesGetErrorBody: TypeAlias = HttpValidationError | RawError


@dataclass(frozen=True, slots=True)
class _ListAuthoritiesEndpointV1RecurringAuthoritiesGetError:
    def map(self, status_code: int, content: bytes) -> ListAuthoritiesEndpointV1RecurringAuthoritiesGetErrorBody:
        match status_code:
            case 422:
                return decode_json[HttpValidationError](content)
            case _:
                return RawError(status_code, content)


list_authorities_endpoint_v1_recurring_authorities_get_error_mapper: Final[
    ErrorMapper[ListAuthoritiesEndpointV1RecurringAuthoritiesGetErrorBody]
] = _ListAuthoritiesEndpointV1RecurringAuthoritiesGetError()
