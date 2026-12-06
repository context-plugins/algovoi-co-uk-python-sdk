from __future__ import annotations

from uuid import UUID

from typing_extensions import TypedDict

from ..core import SdkBaseModel


class TopupInitiateResponse(SdkBaseModel):
    mandate_id: UUID
    paypal_order_id: str
    approval_url: str
    amount_minor: int


class TopupInitiateResponseDict(TypedDict):
    mandate_id: UUID
    paypal_order_id: str
    approval_url: str
    amount_minor: int
