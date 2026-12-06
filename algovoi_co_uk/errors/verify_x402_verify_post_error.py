from __future__ import annotations

from dataclasses import dataclass
from typing import Final, TypeAlias

from ..core import ErrorMapper, RawError, decode_json
from ..models.http_validation_error import HttpValidationError

VerifyX402VerifyPostErrorBody: TypeAlias = HttpValidationError | RawError


@dataclass(frozen=True, slots=True)
class _VerifyX402VerifyPostError:
    def map(self, status_code: int, content: bytes) -> VerifyX402VerifyPostErrorBody:
        match status_code:
            case 422:
                return decode_json[HttpValidationError](content)
            case _:
                return RawError(status_code, content)


verify_x402_verify_post_error_mapper: Final[ErrorMapper[VerifyX402VerifyPostErrorBody]] = _VerifyX402VerifyPostError()
