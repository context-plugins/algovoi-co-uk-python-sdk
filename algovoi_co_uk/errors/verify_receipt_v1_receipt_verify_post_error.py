from __future__ import annotations

from dataclasses import dataclass
from typing import Final, TypeAlias

from ..core import ErrorMapper, RawError, decode_json
from ..models.http_validation_error import HttpValidationError

VerifyReceiptV1ReceiptVerifyPostErrorBody: TypeAlias = HttpValidationError | RawError


@dataclass(frozen=True, slots=True)
class _VerifyReceiptV1ReceiptVerifyPostError:
    def map(self, status_code: int, content: bytes) -> VerifyReceiptV1ReceiptVerifyPostErrorBody:
        match status_code:
            case 422:
                return decode_json[HttpValidationError](content)
            case _:
                return RawError(status_code, content)


verify_receipt_v1_receipt_verify_post_error_mapper: Final[
    ErrorMapper[VerifyReceiptV1ReceiptVerifyPostErrorBody]
] = _VerifyReceiptV1ReceiptVerifyPostError()
