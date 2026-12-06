from __future__ import annotations

from dataclasses import dataclass
from typing import Any, Final, TypeAlias

from ..core import ErrorMapper, RawError, decode_json
from ..models.http_validation_error import HttpValidationError

PayVerifyReceiptPayV1VerifyReceiptPostErrorBody: TypeAlias = dict[str, Any] | HttpValidationError | RawError


@dataclass(frozen=True, slots=True)
class _PayVerifyReceiptPayV1VerifyReceiptPostError:
    def map(self, status_code: int, content: bytes) -> PayVerifyReceiptPayV1VerifyReceiptPostErrorBody:
        match status_code:
            case 402:
                return decode_json[dict[str, Any]](content)
            case 422:
                return decode_json[HttpValidationError](content)
            case _:
                return RawError(status_code, content)


pay_verify_receipt_pay_v1_verify_receipt_post_error_mapper: Final[
    ErrorMapper[PayVerifyReceiptPayV1VerifyReceiptPostErrorBody]
] = _PayVerifyReceiptPayV1VerifyReceiptPostError()
