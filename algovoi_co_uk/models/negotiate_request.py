from __future__ import annotations

from pydantic import ConfigDict
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class NegotiateRequest(SdkBaseModel):
    model_config = ConfigDict(extra="forbid")

    chains: Optional[list[str]] = UNSET
    protocols: Optional[list[str]] = UNSET
    service_id: Optional[str] = UNSET


class NegotiateRequestDict(TypedDict):
    chains: NotRequired[list[str]]
    protocols: NotRequired[list[str]]
    service_id: NotRequired[str]
