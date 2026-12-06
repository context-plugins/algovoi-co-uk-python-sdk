from __future__ import annotations

from uuid import UUID

from typing_extensions import TypedDict

from ..core import RFC3339DateTime, SdkBaseModel


class ChargeItemPublic(SdkBaseModel):
    id: UUID
    amount_minor: int
    currency: str
    chain: str
    description: str
    status: str
    charged_at: RFC3339DateTime


class ChargeItemPublicDict(TypedDict):
    id: UUID
    amount_minor: int
    currency: str
    chain: str
    description: str
    status: str
    charged_at: RFC3339DateTime
