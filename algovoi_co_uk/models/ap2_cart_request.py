from __future__ import annotations

from uuid import UUID

from pydantic import ConfigDict
from typing_extensions import TypedDict

from ..core import SdkBaseModel
from .cart_mandate import CartMandate, CartMandateDict


class Ap2CartRequest(SdkBaseModel):
    """POST /ap2/cart — agent submits a merchant-signed CartMandate."""

    model_config = ConfigDict(extra="forbid")

    intent_id: UUID
    mandate: CartMandate
    """A cart whose contents have been digitally signed by the merchant.

    merchant_authorization is a base64url-encoded JWT (typically RS256) with claims: iss, sub, aud, iat, exp (5-15 min),
    jti, cart_hash. The cart_hash is computed via RFC 8785 JCS over CartContents.

    Spec source: ap2/types/mandate.py"""


class Ap2CartRequestDict(TypedDict):
    intent_id: UUID
    mandate: CartMandateDict
