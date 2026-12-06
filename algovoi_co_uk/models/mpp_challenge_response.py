from __future__ import annotations

from typing import Any

from typing_extensions import TypedDict

from ..core import SdkBaseModel


class MppChallengeResponse(SdkBaseModel):
    challenge: dict[str, Any]
    accepts: list[dict[str, Any]]


class MppChallengeResponseDict(TypedDict):
    challenge: dict[str, Any]
    accepts: list[dict[str, Any]]
