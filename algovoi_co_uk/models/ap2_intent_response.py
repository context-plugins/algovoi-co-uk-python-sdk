from __future__ import annotations

from uuid import UUID

from pydantic import ConfigDict
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .enums.status_ap2_intent_response import StatusAp2IntentResponse, StatusAp2IntentResponseOrStr


class Ap2IntentResponse(SdkBaseModel):
    model_config = ConfigDict(extra="forbid")

    intent_id: Optional[UUID] = UNSET
    status: StatusAp2IntentResponseOrStr = StatusAp2IntentResponse.ACCEPTED
    expires_at: str


class Ap2IntentResponseDict(TypedDict):
    intent_id: NotRequired[UUID]
    status: NotRequired[StatusAp2IntentResponseOrStr]
    expires_at: str
