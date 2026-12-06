from __future__ import annotations

from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .contact_address import ContactAddress, ContactAddressDict
from .payment_details_init_payment_request import PaymentDetailsInitPaymentRequest, PaymentDetailsInitPaymentRequestDict
from .payment_method_data_payment_request import PaymentMethodDataPaymentRequest, PaymentMethodDataPaymentRequestDict
from .payment_options import PaymentOptions, PaymentOptionsDict


class PaymentRequestWithMethodDataAsPaymentMethodDataList(SdkBaseModel):
    """W3C PaymentRequest: the top-level request for payment.

    Spec: https://www.w3.org/TR/payment-request/#paymentrequest-interface"""

    method_data: list[PaymentMethodDataPaymentRequest]
    """Supported payment methods."""

    details: PaymentDetailsInitPaymentRequest
    """Financial details of the transaction."""

    options: Optional[PaymentOptions] = UNSET
    shipping_address: Optional[ContactAddress] = UNSET


class PaymentRequestWithMethodDataAsPaymentMethodDataListDict(TypedDict):
    method_data: list[PaymentMethodDataPaymentRequestDict]
    details: PaymentDetailsInitPaymentRequestDict
    options: NotRequired[PaymentOptionsDict]
    shipping_address: NotRequired[ContactAddressDict]
