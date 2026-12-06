from __future__ import annotations

from dataclasses import dataclass
from typing import Final, TypeAlias

from ..core import ErrorMapper, RawError, decode_json
from ..models.http_validation_error import HttpValidationError

PauseAuthorityEndpointV1RecurringAuthoritiesAuthorityIdPausePostErrorBody: TypeAlias = HttpValidationError | RawError


@dataclass(frozen=True, slots=True)
class _PauseAuthorityEndpointV1RecurringAuthoritiesAuthorityIdPausePostError:
    def map(
        self, status_code: int, content: bytes
    ) -> PauseAuthorityEndpointV1RecurringAuthoritiesAuthorityIdPausePostErrorBody:
        match status_code:
            case 422:
                return decode_json[HttpValidationError](content)
            case _:
                return RawError(status_code, content)


pause_authority_endpoint_v1_recurring_authorities_authority_id_pause_post_error_mapper: Final[
    ErrorMapper[PauseAuthorityEndpointV1RecurringAuthoritiesAuthorityIdPausePostErrorBody]
] = _PauseAuthorityEndpointV1RecurringAuthoritiesAuthorityIdPausePostError()
