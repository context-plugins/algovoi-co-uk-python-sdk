from __future__ import annotations

from typing_extensions import TypedDict

from ..core import SdkBaseModel


class ActivateRequest(SdkBaseModel):
    operator_did: str
    nonce: str


class ActivateRequestDict(TypedDict):
    operator_did: str
    nonce: str
