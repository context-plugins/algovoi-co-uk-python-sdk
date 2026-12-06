from __future__ import annotations

from typing_extensions import TypedDict

from ..core import RFC3339DateTime, SdkBaseModel


class DynamicPaymentLinkResponse(SdkBaseModel):
    id: str
    token: str
    checkout_url: str
    amount_microunits: int
    asset_id: str
    chain: str
    label: str
    expires_at: RFC3339DateTime
    created_at: RFC3339DateTime


class DynamicPaymentLinkResponseDict(TypedDict):
    id: str
    token: str
    checkout_url: str
    amount_microunits: int
    asset_id: str
    chain: str
    label: str
    expires_at: RFC3339DateTime
    created_at: RFC3339DateTime
