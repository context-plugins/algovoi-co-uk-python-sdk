from __future__ import annotations

from typing_extensions import TypedDict

from ..core import SdkBaseModel


class MandatePayResponse(SdkBaseModel):
    charge_id: str
    amount_minor: int
    currency: str
    tx_id: str
    chain: str
    remaining_balance_minor: int
    access_token: str


class MandatePayResponseDict(TypedDict):
    charge_id: str
    amount_minor: int
    currency: str
    tx_id: str
    chain: str
    remaining_balance_minor: int
    access_token: str
