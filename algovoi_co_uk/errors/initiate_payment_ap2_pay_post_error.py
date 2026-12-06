from __future__ import annotations

from dataclasses import dataclass
from typing import Final, TypeAlias

from ..core import ErrorMapper, RawError, decode_json
from ..models.http_validation_error import HttpValidationError

InitiatePaymentAp2PayPostErrorBody: TypeAlias = HttpValidationError | RawError


@dataclass(frozen=True, slots=True)
class _InitiatePaymentAp2PayPostError:
    def map(self, status_code: int, content: bytes) -> InitiatePaymentAp2PayPostErrorBody:
        match status_code:
            case 422:
                return decode_json[HttpValidationError](content)
            case _:
                return RawError(status_code, content)


initiate_payment_ap2_pay_post_error_mapper: Final[
    ErrorMapper[InitiatePaymentAp2PayPostErrorBody]
] = _InitiatePaymentAp2PayPostError()
