from __future__ import annotations

from dataclasses import dataclass
from typing import Final, TypeAlias

from ..core import ErrorMapper, RawError, decode_json
from ..models.http_validation_error import HttpValidationError

CheckoutStatusCheckoutTokenStatusGetErrorBody: TypeAlias = HttpValidationError | RawError


@dataclass(frozen=True, slots=True)
class _CheckoutStatusCheckoutTokenStatusGetError:
    def map(self, status_code: int, content: bytes) -> CheckoutStatusCheckoutTokenStatusGetErrorBody:
        match status_code:
            case 422:
                return decode_json[HttpValidationError](content)
            case _:
                return RawError(status_code, content)


checkout_status_checkout_token_status_get_error_mapper: Final[
    ErrorMapper[CheckoutStatusCheckoutTokenStatusGetErrorBody]
] = _CheckoutStatusCheckoutTokenStatusGetError()
