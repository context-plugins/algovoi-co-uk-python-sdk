from __future__ import annotations

from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class PaymentOptionsPaymentRequest(SdkBaseModel):
    """W3C PaymentOptions: which payer details to collect.

    Spec: https://www.w3.org/TR/payment-request/#dom-paymentoptions"""

    request_payer_name: Optional[bool] = UNSET
    request_payer_email: Optional[bool] = UNSET
    request_payer_phone: Optional[bool] = UNSET
    request_shipping: Optional[bool] = UNSET
    shipping_type: Optional[str] = UNSET
    """``shipping``, ``delivery``, or ``pickup``."""


class PaymentOptionsPaymentRequestDict(TypedDict):
    request_payer_name: NotRequired[bool]
    request_payer_email: NotRequired[bool]
    request_payer_phone: NotRequired[bool]
    request_shipping: NotRequired[bool]
    shipping_type: NotRequired[str]
