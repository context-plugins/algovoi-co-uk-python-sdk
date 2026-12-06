from __future__ import annotations

from dataclasses import dataclass
from typing import Final, TypeAlias

from ..core import ErrorMapper, RawError, decode_json
from ..models.http_validation_error import HttpValidationError

Ap2VerifyV1Ap2VerifyPostErrorBody: TypeAlias = HttpValidationError | RawError


@dataclass(frozen=True, slots=True)
class _Ap2VerifyV1Ap2VerifyPostError:
    def map(self, status_code: int, content: bytes) -> Ap2VerifyV1Ap2VerifyPostErrorBody:
        match status_code:
            case 422:
                return decode_json[HttpValidationError](content)
            case _:
                return RawError(status_code, content)


ap2_verify_v1_ap2_verify_post_error_mapper: Final[
    ErrorMapper[Ap2VerifyV1Ap2VerifyPostErrorBody]
] = _Ap2VerifyV1Ap2VerifyPostError()
