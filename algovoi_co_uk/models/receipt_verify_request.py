from __future__ import annotations

from typing import Any

from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class ReceiptVerifyRequest(SdkBaseModel):
    """Request body for POST /v1/receipt/verify."""

    jws: str
    """Compact JWS string (header.payload.signature) as returned by /compliance/screen (compliance_receipt_jws field) or
    /verify (settlement_attestation_jws field)."""

    expected_payment_hash: Optional[str] = UNSET
    """If supplied, the receipt's payment_hash field must equal this value. Use to bind a receipt to a specific
    transaction. Format: 'sha256:<hex>'."""

    receipt_required: bool = False
    """If True, treat a missing JWS as a MISSING_ENVELOPE error rather than a format error."""

    jwks: Optional[dict[str, Any]] = UNSET
    """Optional external JWKS dict ({'keys': [...]}) for verifying receipts signed by a third-party provider. If
    omitted, AlgoVoi's own platform key is used."""


class ReceiptVerifyRequestDict(TypedDict):
    jws: str
    expected_payment_hash: NotRequired[str]
    receipt_required: NotRequired[bool]
    jwks: NotRequired[dict[str, Any]]
