from __future__ import annotations

from typing_extensions import TypedDict

from ..core import RFC3339DateTime, SdkBaseModel


class ChallengeResponse(SdkBaseModel):
    nonce: str
    message: str
    expires_at: RFC3339DateTime


class ChallengeResponseDict(TypedDict):
    nonce: str
    message: str
    expires_at: RFC3339DateTime
