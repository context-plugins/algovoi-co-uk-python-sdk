from __future__ import annotations

from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class MppVerifyResponse(SdkBaseModel):
    verified: bool
    payer: str = ""
    amount: int = 0
    receipt: str = ""
    error: Optional[str] = UNSET


class MppVerifyResponseDict(TypedDict):
    verified: bool
    payer: NotRequired[str]
    amount: NotRequired[int]
    receipt: NotRequired[str]
    error: NotRequired[str]
