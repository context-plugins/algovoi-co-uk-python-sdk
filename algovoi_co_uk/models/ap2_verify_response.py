from __future__ import annotations

from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class Ap2VerifyResponse(SdkBaseModel):
    verified: bool
    error: Optional[str] = UNSET


class Ap2VerifyResponseDict(TypedDict):
    verified: bool
    error: NotRequired[str]
