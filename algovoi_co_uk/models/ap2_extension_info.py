from __future__ import annotations

from pydantic import ConfigDict
from typing_extensions import TypedDict

from ..core import SdkBaseModel


class Ap2ExtensionInfo(SdkBaseModel):
    """Single extension entry for GET /ap2/extensions discovery response."""

    model_config = ConfigDict(extra="forbid")

    uri: str
    name: str
    version: str
    description: str


class Ap2ExtensionInfoDict(TypedDict):
    uri: str
    name: str
    version: str
    description: str
