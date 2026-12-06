from __future__ import annotations

from dataclasses import dataclass
from typing import Final, TypeAlias

from ..core import ErrorMapper, RawError, decode_json
from ..models.http_validation_error import HttpValidationError

VerifyActionRefVerifyActionRefPostErrorBody: TypeAlias = HttpValidationError | RawError


@dataclass(frozen=True, slots=True)
class _VerifyActionRefVerifyActionRefPostError:
    def map(self, status_code: int, content: bytes) -> VerifyActionRefVerifyActionRefPostErrorBody:
        match status_code:
            case 422:
                return decode_json[HttpValidationError](content)
            case _:
                return RawError(status_code, content)


verify_action_ref_verify_action_ref_post_error_mapper: Final[
    ErrorMapper[VerifyActionRefVerifyActionRefPostErrorBody]
] = _VerifyActionRefVerifyActionRefPostError()
