from __future__ import annotations

from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class MppChallengeRequest(SdkBaseModel):
    resource_id: str
    network: Optional[str] = UNSET


class MppChallengeRequestDict(TypedDict):
    resource_id: str
    network: NotRequired[str]
