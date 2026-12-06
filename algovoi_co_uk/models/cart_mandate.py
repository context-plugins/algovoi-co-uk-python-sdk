from __future__ import annotations

from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .cart_contents_cart_mandate import CartContentsCartMandate, CartContentsCartMandateDict


class CartMandate(SdkBaseModel):
    """A cart whose contents have been digitally signed by the merchant.

    merchant_authorization is a base64url-encoded JWT (typically RS256) with claims: iss, sub, aud, iat, exp (5-15 min),
    jti, cart_hash. The cart_hash is computed via RFC 8785 JCS over CartContents.

    Spec source: ap2/types/mandate.py"""

    contents: CartContentsCartMandate
    """The contents of the cart."""

    merchant_authorization: Optional[str] = UNSET
    """A base64url-encoded JSON Web Token (JWT) that digitally signs the cart contents. Header: alg + kid. Payload: iss,
    sub, aud, iat, exp, jti, cart_hash (RFC 8785 JCS hash of CartContents)."""


class CartMandateDict(TypedDict):
    contents: CartContentsCartMandateDict
    merchant_authorization: NotRequired[str]
