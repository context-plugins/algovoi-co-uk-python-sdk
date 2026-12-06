from __future__ import annotations

from typing_extensions import TypedDict

from ..core import SdkBaseModel


class ActivateBody(SdkBaseModel):
    agent_dids: list[str]


class ActivateBodyDict(TypedDict):
    agent_dids: list[str]
