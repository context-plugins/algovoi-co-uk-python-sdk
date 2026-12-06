from __future__ import annotations

from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .payment_currency_amount_payment_item import PaymentCurrencyAmountPaymentItem, PaymentCurrencyAmountPaymentItemDict


class PaymentItemVariantOcpagy(SdkBaseModel):
    """W3C PaymentItem: an item for purchase and its price.

    Spec: https://www.w3.org/TR/payment-request/#dom-paymentitem"""

    label: str
    """Human-readable description of the item."""

    amount: PaymentCurrencyAmountPaymentItem
    """The monetary amount of the item."""

    pending: Optional[bool] = UNSET
    """If true, the amount is not final."""

    refund_period: int = 30
    """The refund duration for this item, in days."""


class PaymentItemVariantOcpagyDict(TypedDict):
    label: str
    amount: PaymentCurrencyAmountPaymentItemDict
    pending: NotRequired[bool]
    refund_period: NotRequired[int]
