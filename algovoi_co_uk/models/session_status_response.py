from __future__ import annotations

from typing_extensions import TypedDict

from ..core import SdkBaseModel


class SessionStatusResponse(SdkBaseModel):
    jti: str
    spend_cap_usd: float
    spent_usd: float
    remaining_usd: float
    active: bool


class SessionStatusResponseDict(TypedDict):
    jti: str
    spend_cap_usd: float
    spent_usd: float
    remaining_usd: float
    active: bool
