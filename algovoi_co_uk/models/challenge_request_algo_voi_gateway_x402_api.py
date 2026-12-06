from __future__ import annotations

from typing_extensions import TypedDict

from ..core import SdkBaseModel


class ChallengeRequestAlgoVoiGatewayX402Api(SdkBaseModel):
    resource_id: str


class ChallengeRequestAlgoVoiGatewayX402ApiDict(TypedDict):
    resource_id: str
