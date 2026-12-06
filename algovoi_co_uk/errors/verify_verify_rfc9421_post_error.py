from __future__ import annotations

from dataclasses import dataclass
from typing import Final, TypeAlias

from ..core import ErrorMapper, RawError, decode_json
from ..models.http_validation_error import HttpValidationError

VerifyVerifyRfc9421PostErrorBody: TypeAlias = HttpValidationError | RawError


@dataclass(frozen=True, slots=True)
class _VerifyVerifyRfc9421PostError:
    def map(self, status_code: int, content: bytes) -> VerifyVerifyRfc9421PostErrorBody:
        match status_code:
            case 422:
                return decode_json[HttpValidationError](content)
            case _:
                return RawError(status_code, content)


verify_verify_rfc9421_post_error_mapper: Final[
    ErrorMapper[VerifyVerifyRfc9421PostErrorBody]
] = _VerifyVerifyRfc9421PostError()
