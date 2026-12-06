from __future__ import annotations

from typing_extensions import TypedDict

from ..core import SdkBaseModel


class PayoutCreateResponse(SdkBaseModel):
    payout_id: str
    tx_id: str
    network: str
    amount_usd_cents: int
    status: str


class PayoutCreateResponseDict(TypedDict):
    payout_id: str
    tx_id: str
    network: str
    amount_usd_cents: int
    status: str
