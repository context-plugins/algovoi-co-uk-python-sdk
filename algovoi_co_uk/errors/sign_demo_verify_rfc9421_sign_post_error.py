from __future__ import annotations

from dataclasses import dataclass
from typing import Final, TypeAlias

from ..core import ErrorMapper, RawError, decode_json
from ..models.http_validation_error import HttpValidationError

SignDemoVerifyRfc9421SignPostErrorBody: TypeAlias = HttpValidationError | RawError


@dataclass(frozen=True, slots=True)
class _SignDemoVerifyRfc9421SignPostError:
    def map(self, status_code: int, content: bytes) -> SignDemoVerifyRfc9421SignPostErrorBody:
        match status_code:
            case 422:
                return decode_json[HttpValidationError](content)
            case _:
                return RawError(status_code, content)


sign_demo_verify_rfc9421_sign_post_error_mapper: Final[
    ErrorMapper[SignDemoVerifyRfc9421SignPostErrorBody]
] = _SignDemoVerifyRfc9421SignPostError()
