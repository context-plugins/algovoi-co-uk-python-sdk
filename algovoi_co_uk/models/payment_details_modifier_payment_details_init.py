from __future__ import annotations

from typing import Any

from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .payment_item import PaymentItem, PaymentItemDict


class PaymentDetailsModifierPaymentDetailsInit(SdkBaseModel):
    """W3C PaymentDetailsModifier: method-specific price adjustments.

    Spec: https://www.w3.org/TR/payment-request/#dom-paymentdetailsmodifier"""

    supported_methods: str
    """The payment method ID that this modifier applies to."""

    total: Optional[PaymentItem] = UNSET
    """Overrides the original item total."""

    additional_display_items: Optional[list[PaymentItem]] = UNSET
    data: Optional[dict[str, Any]] = UNSET


class PaymentDetailsModifierPaymentDetailsInitDict(TypedDict):
    supported_methods: str
    total: NotRequired[PaymentItemDict]
    additional_display_items: NotRequired[list[PaymentItemDict]]
    data: NotRequired[dict[str, Any]]
