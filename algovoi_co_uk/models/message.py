from __future__ import annotations

from typing import Any

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .part import Part, PartDict


class Message(SdkBaseModel):
    message_id: Optional[str] = Field(default=UNSET, alias="messageId")
    context_id: Optional[str] = Field(default=UNSET, alias="contextId")
    task_id: Optional[str] = Field(default=UNSET, alias="taskId")
    role: str = "user"
    parts: Optional[list[Part]] = UNSET
    metadata: Optional[dict[str, Any]] = UNSET


class MessageDict(TypedDict):
    message_id: NotRequired[str]
    context_id: NotRequired[str]
    task_id: NotRequired[str]
    role: NotRequired[str]
    parts: NotRequired[list[PartDict]]
    metadata: NotRequired[dict[str, Any]]
