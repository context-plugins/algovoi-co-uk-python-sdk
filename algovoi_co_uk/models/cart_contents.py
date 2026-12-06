from __future__ import annotations

from typing_extensions import TypedDict

from ..core import SdkBaseModel
from .payment_request_cart_contents import PaymentRequestCartContents, PaymentRequestCartContentsDict


class CartContents(SdkBaseModel):
    """The detailed contents of a cart.

    This object is signed by the merchant to create a CartMandate (the signature travels in
    CartMandate.merchant_authorization as a base64url JWT).

    Spec source: ap2/types/mandate.py"""

    id: str
    """A unique identifier for this cart."""

    user_cart_confirmation_required: bool
    """If true, the merchant requires the user to confirm the cart before the purchase can be completed."""

    payment_request: PaymentRequestCartContents
    """The W3C PaymentRequest object to initiate payment. This contains the items being purchased, prices, and the set
    of payment methods accepted by the merchant for this cart."""

    cart_expiry: str
    """When this cart expires, in ISO 8601 format."""

    merchant_name: str
    """The name of the merchant."""


class CartContentsDict(TypedDict):
    id: str
    user_cart_confirmation_required: bool
    payment_request: PaymentRequestCartContentsDict
    cart_expiry: str
    merchant_name: str
