from __future__ import annotations

from typing import Any

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class Part(SdkBaseModel):
    kind: str = "data"
    data: Optional[dict[str, Any]] = UNSET
    text: Optional[str] = UNSET
    file: Optional[dict[str, Any]] = UNSET
    url: Optional[str] = UNSET
    raw: Optional[str] = UNSET
    filename: Optional[str] = UNSET
    media_type: Optional[str] = Field(default=UNSET, alias="mediaType")
    mime_type: Optional[str] = Field(default=UNSET, alias="mimeType")


class PartDict(TypedDict):
    kind: NotRequired[str]
    data: NotRequired[dict[str, Any]]
    text: NotRequired[str]
    file: NotRequired[dict[str, Any]]
    url: NotRequired[str]
    raw: NotRequired[str]
    filename: NotRequired[str]
    media_type: NotRequired[str]
    mime_type: NotRequired[str]
