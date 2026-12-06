from __future__ import annotations

from typing import Any
from uuid import UUID

from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class CheckoutVerifyResponse(SdkBaseModel):
    """Successful verification response."""

    payment_ledger_id: Optional[UUID] = UNSET
    status: str
    redirect_url: Optional[str] = UNSET
    settlement_attestation: Optional[dict[str, Any]] = UNSET
    settlement_attestation_jws: Optional[str] = UNSET


class CheckoutVerifyResponseDict(TypedDict):
    payment_ledger_id: NotRequired[UUID]
    status: str
    redirect_url: NotRequired[str]
    settlement_attestation: NotRequired[dict[str, Any]]
    settlement_attestation_jws: NotRequired[str]
