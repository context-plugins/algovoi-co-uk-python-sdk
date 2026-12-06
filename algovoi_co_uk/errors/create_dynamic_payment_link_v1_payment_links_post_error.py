from __future__ import annotations

from dataclasses import dataclass
from typing import Final, TypeAlias

from ..core import ErrorMapper, RawError, decode_json
from ..models.http_validation_error import HttpValidationError

CreateDynamicPaymentLinkV1PaymentLinksPostErrorBody: TypeAlias = HttpValidationError | RawError


@dataclass(frozen=True, slots=True)
class _CreateDynamicPaymentLinkV1PaymentLinksPostError:
    def map(self, status_code: int, content: bytes) -> CreateDynamicPaymentLinkV1PaymentLinksPostErrorBody:
        match status_code:
            case 422:
                return decode_json[HttpValidationError](content)
            case _:
                return RawError(status_code, content)


create_dynamic_payment_link_v1_payment_links_post_error_mapper: Final[
    ErrorMapper[CreateDynamicPaymentLinkV1PaymentLinksPostErrorBody]
] = _CreateDynamicPaymentLinkV1PaymentLinksPostError()
