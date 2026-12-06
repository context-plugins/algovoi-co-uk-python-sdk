from __future__ import annotations

from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class ScreenRequest(SdkBaseModel):
    recipient_address: str
    network: str
    amount_microunits: Optional[int] = UNSET
    asset: Optional[str] = UNSET


class ScreenRequestDict(TypedDict):
    recipient_address: str
    network: str
    amount_microunits: NotRequired[int]
    asset: NotRequired[str]
