from __future__ import annotations

from pydantic import ConfigDict
from typing_extensions import TypedDict

from ..core import SdkBaseModel


class VerifyRequest(SdkBaseModel):
    model_config = ConfigDict(extra="forbid")

    nonce: str
    signature: str


class VerifyRequestDict(TypedDict):
    nonce: str
    signature: str
