from __future__ import annotations

from typing_extensions import NotRequired, TypedDict

from ..core import SdkBaseModel


class TokenResponse(SdkBaseModel):
    token: str
    token_type: str = "Bearer"
    expires_in: int
    spend_cap_usd: float
    jti: str


class TokenResponseDict(TypedDict):
    token: str
    token_type: NotRequired[str]
    expires_in: int
    spend_cap_usd: float
    jti: str
