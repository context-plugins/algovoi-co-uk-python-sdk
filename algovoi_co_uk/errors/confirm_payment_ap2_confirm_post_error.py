from __future__ import annotations

from dataclasses import dataclass
from typing import Final, TypeAlias

from ..core import ErrorMapper, RawError, decode_json
from ..models.http_validation_error import HttpValidationError

ConfirmPaymentAp2ConfirmPostErrorBody: TypeAlias = HttpValidationError | RawError


@dataclass(frozen=True, slots=True)
class _ConfirmPaymentAp2ConfirmPostError:
    def map(self, status_code: int, content: bytes) -> ConfirmPaymentAp2ConfirmPostErrorBody:
        match status_code:
            case 422:
                return decode_json[HttpValidationError](content)
            case _:
                return RawError(status_code, content)


confirm_payment_ap2_confirm_post_error_mapper: Final[
    ErrorMapper[ConfirmPaymentAp2ConfirmPostErrorBody]
] = _ConfirmPaymentAp2ConfirmPostError()
