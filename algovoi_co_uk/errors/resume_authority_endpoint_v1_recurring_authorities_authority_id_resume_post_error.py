from __future__ import annotations

from dataclasses import dataclass
from typing import Final, TypeAlias

from ..core import ErrorMapper, RawError, decode_json
from ..models.http_validation_error import HttpValidationError

ResumeAuthorityEndpointV1RecurringAuthoritiesAuthorityIdResumePostErrorBody: TypeAlias = HttpValidationError | RawError


@dataclass(frozen=True, slots=True)
class _ResumeAuthorityEndpointV1RecurringAuthoritiesAuthorityIdResumePostError:
    def map(
        self, status_code: int, content: bytes
    ) -> ResumeAuthorityEndpointV1RecurringAuthoritiesAuthorityIdResumePostErrorBody:
        match status_code:
            case 422:
                return decode_json[HttpValidationError](content)
            case _:
                return RawError(status_code, content)


resume_authority_endpoint_v1_recurring_authorities_authority_id_resume_post_error_mapper: Final[
    ErrorMapper[ResumeAuthorityEndpointV1RecurringAuthoritiesAuthorityIdResumePostErrorBody]
] = _ResumeAuthorityEndpointV1RecurringAuthoritiesAuthorityIdResumePostError()
