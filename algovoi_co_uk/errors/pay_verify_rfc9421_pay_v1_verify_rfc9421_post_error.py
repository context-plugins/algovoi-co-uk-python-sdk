from __future__ import annotations

from dataclasses import dataclass
from typing import Any, Final, TypeAlias

from ..core import ErrorMapper, RawError, decode_json
from ..models.http_validation_error import HttpValidationError

PayVerifyRfc9421PayV1VerifyRfc9421PostErrorBody: TypeAlias = dict[str, Any] | HttpValidationError | RawError


@dataclass(frozen=True, slots=True)
class _PayVerifyRfc9421PayV1VerifyRfc9421PostError:
    def map(self, status_code: int, content: bytes) -> PayVerifyRfc9421PayV1VerifyRfc9421PostErrorBody:
        match status_code:
            case 402:
                return decode_json[dict[str, Any]](content)
            case 422:
                return decode_json[HttpValidationError](content)
            case _:
                return RawError(status_code, content)


pay_verify_rfc9421_pay_v1_verify_rfc9421_post_error_mapper: Final[
    ErrorMapper[PayVerifyRfc9421PayV1VerifyRfc9421PostErrorBody]
] = _PayVerifyRfc9421PayV1VerifyRfc9421PostError()
