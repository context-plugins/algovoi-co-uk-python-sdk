from __future__ import annotations

from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .contact_address import ContactAddress, ContactAddressDict
from .payment_details_init_payment_request_with_display_items_as_payment_item_list import (
    PaymentDetailsInitPaymentRequestWithDisplayItemsAsPaymentItemList,
    PaymentDetailsInitPaymentRequestWithDisplayItemsAsPaymentItemListDict,
)
from .payment_method_data import PaymentMethodData, PaymentMethodDataDict
from .payment_options import PaymentOptions, PaymentOptionsDict


class PaymentRequest(SdkBaseModel):
    """W3C PaymentRequest — the top-level request for payment.

    Spec: https://www.w3.org/TR/payment-request/#paymentrequest-interface"""

    method_data: list[PaymentMethodData]
    """Supported payment methods."""

    details: PaymentDetailsInitPaymentRequestWithDisplayItemsAsPaymentItemList
    """Financial details of the transaction."""

    options: Optional[PaymentOptions] = UNSET
    shipping_address: Optional[ContactAddress] = UNSET


class PaymentRequestDict(TypedDict):
    method_data: list[PaymentMethodDataDict]
    details: PaymentDetailsInitPaymentRequestWithDisplayItemsAsPaymentItemListDict
    options: NotRequired[PaymentOptionsDict]
    shipping_address: NotRequired[ContactAddressDict]
