from __future__ import annotations

from uuid import UUID

from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, RFC3339DateTime, SdkBaseModel
from .charge_item_public import ChargeItemPublic, ChargeItemPublicDict


class MandatePortalResponse(SdkBaseModel):
    mandate_id: UUID
    display_name: str
    balance_minor: int
    currency: str
    period: str
    period_cap_minor: int
    period_spent_minor: int
    status: str
    token: Optional[str] = UNSET
    created_at: RFC3339DateTime
    expires_at: RFC3339DateTime
    recent_charges: list[ChargeItemPublic]


class MandatePortalResponseDict(TypedDict):
    mandate_id: UUID
    display_name: str
    balance_minor: int
    currency: str
    period: str
    period_cap_minor: int
    period_spent_minor: int
    status: str
    token: NotRequired[str]
    created_at: RFC3339DateTime
    expires_at: RFC3339DateTime
    recent_charges: list[ChargeItemPublicDict]
