from __future__ import annotations

from dataclasses import dataclass
from typing import Final, TypeAlias

from ..core import ErrorMapper, RawError, decode_json
from ..models.http_validation_error import HttpValidationError

DetectPaymentCheckoutTokenDetectGetErrorBody: TypeAlias = HttpValidationError | RawError


@dataclass(frozen=True, slots=True)
class _DetectPaymentCheckoutTokenDetectGetError:
    def map(self, status_code: int, content: bytes) -> DetectPaymentCheckoutTokenDetectGetErrorBody:
        match status_code:
            case 422:
                return decode_json[HttpValidationError](content)
            case _:
                return RawError(status_code, content)


detect_payment_checkout_token_detect_get_error_mapper: Final[
    ErrorMapper[DetectPaymentCheckoutTokenDetectGetErrorBody]
] = _DetectPaymentCheckoutTokenDetectGetError()
