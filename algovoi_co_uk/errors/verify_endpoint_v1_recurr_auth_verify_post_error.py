from __future__ import annotations

from dataclasses import dataclass
from typing import Final, TypeAlias

from ..core import ErrorMapper, RawError, decode_json
from ..models.http_validation_error import HttpValidationError

VerifyEndpointV1RecurrAuthVerifyPostErrorBody: TypeAlias = HttpValidationError | RawError


@dataclass(frozen=True, slots=True)
class _VerifyEndpointV1RecurrAuthVerifyPostError:
    def map(self, status_code: int, content: bytes) -> VerifyEndpointV1RecurrAuthVerifyPostErrorBody:
        match status_code:
            case 422:
                return decode_json[HttpValidationError](content)
            case _:
                return RawError(status_code, content)


verify_endpoint_v1_recurr_auth_verify_post_error_mapper: Final[
    ErrorMapper[VerifyEndpointV1RecurrAuthVerifyPostErrorBody]
] = _VerifyEndpointV1RecurrAuthVerifyPostError()
