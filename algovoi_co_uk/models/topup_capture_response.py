from __future__ import annotations

from uuid import UUID

from typing_extensions import TypedDict

from ..core import SdkBaseModel


class TopupCaptureResponse(SdkBaseModel):
    mandate_id: UUID
    new_balance_minor: int
    added_minor: int
    paypal_order_id: str


class TopupCaptureResponseDict(TypedDict):
    mandate_id: UUID
    new_balance_minor: int
    added_minor: int
    paypal_order_id: str
