from __future__ import annotations

from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class CheckoutVerifyRequest(SdkBaseModel):
    """Body for POST /checkout/{token}/verify (gateway-side, unauthenticated)."""

    tx_id: str
    chain: Optional[str] = UNSET


class CheckoutVerifyRequestDict(TypedDict):
    tx_id: str
    chain: NotRequired[str]
