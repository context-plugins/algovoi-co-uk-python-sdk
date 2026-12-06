from __future__ import annotations

from typing_extensions import TypedDict

from ..core import SdkBaseModel


class PaymentCurrencyAmountVariantNplysa(SdkBaseModel):
    """W3C PaymentCurrencyAmount: monetary value with ISO 4217 currency code.

    Spec: https://www.w3.org/TR/payment-request/#dom-paymentcurrencyamount"""

    currency: str
    """Three-letter ISO 4217 currency code."""

    value: float
    """The monetary value."""


class PaymentCurrencyAmountVariantNplysaDict(TypedDict):
    currency: str
    value: float
