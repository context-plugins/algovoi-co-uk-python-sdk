from __future__ import annotations

from typing_extensions import TypedDict

from ..core import SdkBaseModel


class PaymentCurrencyAmountPaymentItem(SdkBaseModel):
    """The monetary amount of the item."""

    currency: str
    """Three-letter ISO 4217 currency code."""

    value: float
    """The monetary value."""


class PaymentCurrencyAmountPaymentItemDict(TypedDict):
    currency: str
    value: float
