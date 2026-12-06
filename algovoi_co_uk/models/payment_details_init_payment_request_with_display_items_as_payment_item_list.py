from __future__ import annotations

from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .payment_details_modifier import PaymentDetailsModifier, PaymentDetailsModifierDict
from .payment_item import PaymentItem, PaymentItemDict
from .payment_item_variant_ccydls import PaymentItemVariantCcydls, PaymentItemVariantCcydlsDict
from .payment_shipping_option import PaymentShippingOption, PaymentShippingOptionDict


class PaymentDetailsInitPaymentRequestWithDisplayItemsAsPaymentItemList(SdkBaseModel):
    """Financial details of the transaction."""

    id: str
    """Unique identifier for the payment request."""

    display_items: list[PaymentItem]
    """Items displayed to the user."""

    shipping_options: Optional[list[PaymentShippingOption]] = UNSET
    modifiers: Optional[list[PaymentDetailsModifier]] = UNSET
    total: PaymentItemVariantCcydls
    """The total payment amount."""


class PaymentDetailsInitPaymentRequestWithDisplayItemsAsPaymentItemListDict(TypedDict):
    id: str
    display_items: list[PaymentItemDict]
    shipping_options: NotRequired[list[PaymentShippingOptionDict]]
    modifiers: NotRequired[list[PaymentDetailsModifierDict]]
    total: PaymentItemVariantCcydlsDict
