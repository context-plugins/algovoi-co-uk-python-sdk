from __future__ import annotations

from pydantic import ConfigDict
from typing_extensions import NotRequired, TypedDict

from ..core import SdkBaseModel
from .ap2_extension_info import Ap2ExtensionInfo, Ap2ExtensionInfoDict


class Ap2ExtensionsResponse(SdkBaseModel):
    """GET /ap2/extensions — list of extensions this gateway supports."""

    model_config = ConfigDict(extra="forbid")

    ap2_version: str = "0.1"
    extensions: list[Ap2ExtensionInfo]


class Ap2ExtensionsResponseDict(TypedDict):
    ap2_version: NotRequired[str]
    extensions: list[Ap2ExtensionInfoDict]
