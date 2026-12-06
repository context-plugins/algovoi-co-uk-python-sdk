from __future__ import annotations

from typing_extensions import NotRequired, TypedDict

from ..core import SdkBaseModel


class CancelSubscriptionBody(SdkBaseModel):
    at_period_end: bool = False


class CancelSubscriptionBodyDict(TypedDict):
    at_period_end: NotRequired[bool]
