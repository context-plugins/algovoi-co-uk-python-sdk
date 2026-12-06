from __future__ import annotations

from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .payment_currency_amount_payment_shipping_option import (
    PaymentCurrencyAmountPaymentShippingOption,
    PaymentCurrencyAmountPaymentShippingOptionDict,
)


class PaymentShippingOption(SdkBaseModel):
    """W3C PaymentShippingOption.

    Spec: https://www.w3.org/TR/payment-request/#dom-paymentshippingoption"""

    id: str
    """Unique identifier for the shipping option."""

    label: str
    """Human-readable description."""

    amount: PaymentCurrencyAmountPaymentShippingOption
    """Cost of this shipping option."""

    selected: Optional[bool] = UNSET
    """If true, the default option."""


class PaymentShippingOptionDict(TypedDict):
    id: str
    label: str
    amount: PaymentCurrencyAmountPaymentShippingOptionDict
    selected: NotRequired[bool]
