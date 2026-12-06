from __future__ import annotations

from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .payment_item_variant_ccydls import PaymentItemVariantCcydls, PaymentItemVariantCcydlsDict
from .payment_response_payment_mandate_contents import (
    PaymentResponsePaymentMandateContents,
    PaymentResponsePaymentMandateContentsDict,
)


class PaymentMandateContents(SdkBaseModel):
    """The data contents of a PaymentMandate.

    Spec source: ap2/types/mandate.py"""

    payment_mandate_id: str
    """Unique identifier for this payment mandate."""

    payment_details_id: str
    """Unique identifier for the payment request."""

    payment_details_total: PaymentItemVariantCcydls
    """The total payment amount."""

    payment_response: PaymentResponsePaymentMandateContents
    """The payment response containing details of the chosen payment method."""

    merchant_agent: str
    """Identifier for the merchant."""

    timestamp: Optional[str] = UNSET
    """Creation time of the mandate, in ISO 8601 format."""


class PaymentMandateContentsDict(TypedDict):
    payment_mandate_id: str
    payment_details_id: str
    payment_details_total: PaymentItemVariantCcydlsDict
    payment_response: PaymentResponsePaymentMandateContentsDict
    merchant_agent: str
    timestamp: NotRequired[str]
