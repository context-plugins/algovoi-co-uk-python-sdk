from __future__ import annotations

from typing import Any

from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .message import Message, MessageDict


class SendMessageRequest(SdkBaseModel):
    message: Message
    configuration: Optional[dict[str, Any]] = UNSET


class SendMessageRequestDict(TypedDict):
    message: MessageDict
    configuration: NotRequired[dict[str, Any]]
