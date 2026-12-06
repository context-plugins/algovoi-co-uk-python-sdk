from __future__ import annotations

from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .contact_address import ContactAddress, ContactAddressDict
from .payment_details_init_payment_request_cart_contents import (
    PaymentDetailsInitPaymentRequestCartContents,
    PaymentDetailsInitPaymentRequestCartContentsDict,
)
from .payment_method_data import PaymentMethodData, PaymentMethodDataDict
from .payment_options import PaymentOptions, PaymentOptionsDict


class PaymentRequestCartContents(SdkBaseModel):
    """The W3C PaymentRequest object to initiate payment. This contains the items being purchased, prices, and the set
    of payment methods accepted by the merchant for this cart."""

    method_data: list[PaymentMethodData]
    """Supported payment methods."""

    details: PaymentDetailsInitPaymentRequestCartContents
    """Financial details of the transaction."""

    options: Optional[PaymentOptions] = UNSET
    shipping_address: Optional[ContactAddress] = UNSET


class PaymentRequestCartContentsDict(TypedDict):
    method_data: list[PaymentMethodDataDict]
    details: PaymentDetailsInitPaymentRequestCartContentsDict
    options: NotRequired[PaymentOptionsDict]
    shipping_address: NotRequired[ContactAddressDict]
