from __future__ import annotations

from typing import Any

from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .contact_address import ContactAddress, ContactAddressDict
from .payment_shipping_option import PaymentShippingOption, PaymentShippingOptionDict


class PaymentResponseVariantXjyqaj(SdkBaseModel):
    """W3C PaymentResponse: user's chosen payment method + approval.

    For AlgoVoi crypto payments, ``details`` contains a CryptoPaymentResponse struct (see ap2_ext_crypto.py) with tx_id,
    network, and note field.

    Spec: https://www.w3.org/TR/payment-request/#paymentresponse-interface"""

    request_id: str
    """Unique ID from the original PaymentRequest."""

    method_name: str
    """The payment method chosen by the user."""

    details: Optional[dict[str, Any]] = UNSET
    """Payment-method-specific transaction data."""

    shipping_address: Optional[ContactAddress] = UNSET
    shipping_option: Optional[PaymentShippingOption] = UNSET
    payer_name: Optional[str] = UNSET
    payer_email: Optional[str] = UNSET
    payer_phone: Optional[str] = UNSET


class PaymentResponseVariantXjyqajDict(TypedDict):
    request_id: str
    method_name: str
    details: NotRequired[dict[str, Any]]
    shipping_address: NotRequired[ContactAddressDict]
    shipping_option: NotRequired[PaymentShippingOptionDict]
    payer_name: NotRequired[str]
    payer_email: NotRequired[str]
    payer_phone: NotRequired[str]
