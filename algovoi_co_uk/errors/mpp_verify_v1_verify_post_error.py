from __future__ import annotations

from dataclasses import dataclass
from typing import Final, TypeAlias

from ..core import ErrorMapper, RawError, decode_json
from ..models.http_validation_error import HttpValidationError

MppVerifyV1VerifyPostErrorBody: TypeAlias = HttpValidationError | RawError


@dataclass(frozen=True, slots=True)
class _MppVerifyV1VerifyPostError:
    def map(self, status_code: int, content: bytes) -> MppVerifyV1VerifyPostErrorBody:
        match status_code:
            case 422:
                return decode_json[HttpValidationError](content)
            case _:
                return RawError(status_code, content)


mpp_verify_v1_verify_post_error_mapper: Final[
    ErrorMapper[MppVerifyV1VerifyPostErrorBody]
] = _MppVerifyV1VerifyPostError()
