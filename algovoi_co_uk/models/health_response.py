from __future__ import annotations

from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class HealthResponse(SdkBaseModel):
    ok: Optional[bool] = UNSET
    service: Optional[str] = UNSET


class HealthResponseDict(TypedDict):
    ok: NotRequired[bool]
    service: NotRequired[str]
