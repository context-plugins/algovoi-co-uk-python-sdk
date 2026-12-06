from __future__ import annotations

from typing_extensions import TypedDict

from ..core import SdkBaseModel


class PaymentCurrencyAmountPaymentShippingOption(SdkBaseModel):
    """Cost of this shipping option."""

    currency: str
    """Three-letter ISO 4217 currency code."""

    value: float
    """The monetary value."""


class PaymentCurrencyAmountPaymentShippingOptionDict(TypedDict):
    currency: str
    value: float
