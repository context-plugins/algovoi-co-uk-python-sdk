from __future__ import annotations

from pydantic import ConfigDict
from typing_extensions import TypedDict

from ..core import SdkBaseModel
from .payment_mandate import PaymentMandate, PaymentMandateDict


class Ap2PayRequest(SdkBaseModel):
    """POST /ap2/pay — agent submits a PaymentMandate with user_authorization."""

    model_config = ConfigDict(extra="forbid")

    cart_id: str
    mandate: PaymentMandate
    """User's instructions and authorization for payment.

    user_authorization is a base64url-encoded SD-JWT-VC (Selective Disclosure Verifiable Credential) containing an
    issuer-signed JWT authorizing a 'cnf' claim and a key-binding JWT with transaction_data including the hashes of
    CartMandate and PaymentMandateContents (RFC 8785 JCS).

    Spec source: ap2/types/mandate.py"""


class Ap2PayRequestDict(TypedDict):
    cart_id: str
    mandate: PaymentMandateDict
