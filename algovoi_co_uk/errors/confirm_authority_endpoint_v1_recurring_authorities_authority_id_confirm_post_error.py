from __future__ import annotations

from dataclasses import dataclass
from typing import Final, TypeAlias

from ..core import ErrorMapper, RawError, decode_json
from ..models.http_validation_error import HttpValidationError

ConfirmAuthorityEndpointV1RecurringAuthoritiesAuthorityIdConfirmPostErrorBody: TypeAlias = (
    HttpValidationError | RawError
)


@dataclass(frozen=True, slots=True)
class _ConfirmAuthorityEndpointV1RecurringAuthoritiesAuthorityIdConfirmPostError:
    def map(
        self, status_code: int, content: bytes
    ) -> ConfirmAuthorityEndpointV1RecurringAuthoritiesAuthorityIdConfirmPostErrorBody:
        match status_code:
            case 422:
                return decode_json[HttpValidationError](content)
            case _:
                return RawError(status_code, content)


confirm_authority_endpoint_v1_recurring_authorities_authority_id_confirm_post_error_mapper: Final[
    ErrorMapper[ConfirmAuthorityEndpointV1RecurringAuthoritiesAuthorityIdConfirmPostErrorBody]
] = _ConfirmAuthorityEndpointV1RecurringAuthoritiesAuthorityIdConfirmPostError()
