from __future__ import annotations

from dataclasses import dataclass
from typing import Final, TypeAlias

from ..core import ErrorMapper, RawError, decode_json
from ..models.http_validation_error import HttpValidationError

RevokeAuthorityEndpointV1RecurringAuthoritiesAuthorityIdRevokePostErrorBody: TypeAlias = HttpValidationError | RawError


@dataclass(frozen=True, slots=True)
class _RevokeAuthorityEndpointV1RecurringAuthoritiesAuthorityIdRevokePostError:
    def map(
        self, status_code: int, content: bytes
    ) -> RevokeAuthorityEndpointV1RecurringAuthoritiesAuthorityIdRevokePostErrorBody:
        match status_code:
            case 422:
                return decode_json[HttpValidationError](content)
            case _:
                return RawError(status_code, content)


revoke_authority_endpoint_v1_recurring_authorities_authority_id_revoke_post_error_mapper: Final[
    ErrorMapper[RevokeAuthorityEndpointV1RecurringAuthoritiesAuthorityIdRevokePostErrorBody]
] = _RevokeAuthorityEndpointV1RecurringAuthoritiesAuthorityIdRevokePostError()
