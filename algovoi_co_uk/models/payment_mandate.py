from __future__ import annotations

from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .payment_mandate_contents_payment_mandate import (
    PaymentMandateContentsPaymentMandate,
    PaymentMandateContentsPaymentMandateDict,
)


class PaymentMandate(SdkBaseModel):
    """User's instructions and authorization for payment.

    user_authorization is a base64url-encoded SD-JWT-VC (Selective Disclosure Verifiable Credential) containing an
    issuer-signed JWT authorizing a 'cnf' claim and a key-binding JWT with transaction_data including the hashes of
    CartMandate and PaymentMandateContents (RFC 8785 JCS).

    Spec source: ap2/types/mandate.py"""

    payment_mandate_contents: PaymentMandateContentsPaymentMandate
    """The data contents of the payment mandate."""

    user_authorization: Optional[str] = UNSET
    """Base64url-encoded SD-JWT-VC verifiable presentation binding the user's consent to the CartMandate +
    PaymentMandateContents hashes via a key-binding JWT's transaction_data claim."""


class PaymentMandateDict(TypedDict):
    payment_mandate_contents: PaymentMandateContentsPaymentMandateDict
    user_authorization: NotRequired[str]
