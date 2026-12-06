from __future__ import annotations

from typing import Any

from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class PaymentMethodDataPaymentRequest(SdkBaseModel):
    """W3C PaymentMethodData: identifies a payment method and method-specific data.

    For AlgoVoi crypto payments, ``supported_methods`` is set to the AlgoVoi crypto extension URI
    (https://api.algovoi.co.uk/ap2/extensions/crypto-algo/v1) and ``data`` contains the CryptoPaymentDetails struct (see
    ap2_ext_crypto.py).

    Spec: https://www.w3.org/TR/payment-request/#dom-paymentmethoddata"""

    supported_methods: str
    """A string identifying the payment method."""

    data: Optional[dict[str, Any]] = UNSET
    """Payment method specific details."""


class PaymentMethodDataPaymentRequestDict(TypedDict):
    supported_methods: str
    data: NotRequired[dict[str, Any]]
