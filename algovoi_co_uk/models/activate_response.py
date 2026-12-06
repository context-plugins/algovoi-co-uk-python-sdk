from __future__ import annotations

from typing_extensions import TypedDict

from ..core import SdkBaseModel


class ActivateResponse(SdkBaseModel):
    token: str
    expires_at: str
    license_kid: str


class ActivateResponseDict(TypedDict):
    token: str
    expires_at: str
    license_kid: str
