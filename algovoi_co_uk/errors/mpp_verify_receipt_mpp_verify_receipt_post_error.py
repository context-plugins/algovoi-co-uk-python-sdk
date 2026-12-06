from __future__ import annotations

from dataclasses import dataclass
from typing import Final, TypeAlias

from ..core import ErrorMapper, RawError, decode_json
from ..models.http_validation_error import HttpValidationError

MppVerifyReceiptMppVerifyReceiptPostErrorBody: TypeAlias = HttpValidationError | RawError


@dataclass(frozen=True, slots=True)
class _MppVerifyReceiptMppVerifyReceiptPostError:
    def map(self, status_code: int, content: bytes) -> MppVerifyReceiptMppVerifyReceiptPostErrorBody:
        match status_code:
            case 422:
                return decode_json[HttpValidationError](content)
            case _:
                return RawError(status_code, content)


mpp_verify_receipt_mpp_verify_receipt_post_error_mapper: Final[
    ErrorMapper[MppVerifyReceiptMppVerifyReceiptPostErrorBody]
] = _MppVerifyReceiptMppVerifyReceiptPostError()
