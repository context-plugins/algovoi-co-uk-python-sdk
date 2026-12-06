from __future__ import annotations

from pydantic import ConfigDict
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class Ap2CartRequestWithServiceId(SdkBaseModel):
    model_config = ConfigDict(extra="forbid")

    service_id: str
    network: Optional[str] = UNSET


class Ap2CartRequestWithServiceIdDict(TypedDict):
    service_id: str
    network: NotRequired[str]
