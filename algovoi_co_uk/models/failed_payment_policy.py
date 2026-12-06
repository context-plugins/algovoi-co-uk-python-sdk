from __future__ import annotations

from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .enums.on_fail import OnFail, OnFailOrStr


class FailedPaymentPolicy(SdkBaseModel):
    max_retries: int = 3
    intervals_hours: Optional[list[int]] = UNSET
    on_fail: OnFailOrStr = OnFail.CANCEL


class FailedPaymentPolicyDict(TypedDict):
    max_retries: NotRequired[int]
    intervals_hours: NotRequired[list[int]]
    on_fail: NotRequired[OnFailOrStr]
