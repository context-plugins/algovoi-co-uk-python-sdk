from __future__ import annotations

from typing import Any

from pydantic import ConfigDict
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .cart_mandate import CartMandate, CartMandateDict
from .payment_mandate import PaymentMandate, PaymentMandateDict


class Ap2PayRequestWithCart(SdkBaseModel):
    model_config = ConfigDict(extra="forbid")

    cart: CartMandate
    """A cart whose contents have been digitally signed by the merchant.

    merchant_authorization is a base64url-encoded JWT (typically RS256) with claims: iss, sub, aud, iat, exp (5-15 min),
    jti, cart_hash. The cart_hash is computed via RFC 8785 JCS over CartContents.

    Spec source: ap2/types/mandate.py"""

    mandate: PaymentMandate
    """User's instructions and authorization for payment.

    user_authorization is a base64url-encoded SD-JWT-VC (Selective Disclosure Verifiable Credential) containing an
    issuer-signed JWT authorizing a 'cnf' claim and a key-binding JWT with transaction_data including the hashes of
    CartMandate and PaymentMandateContents (RFC 8785 JCS).

    Spec source: ap2/types/mandate.py"""

    input: Optional[dict[str, Any]] = UNSET
    x_payment: Optional[str] = UNSET


class Ap2PayRequestWithCartDict(TypedDict):
    cart: CartMandateDict
    mandate: PaymentMandateDict
    input: NotRequired[dict[str, Any]]
    x_payment: NotRequired[str]
