from __future__ import annotations

from typing import Any

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Date, Optional, SdkBaseModel
from .accept import Accept, AcceptDict


class Resource(SdkBaseModel):
    resource: Optional[str] = UNSET
    type_: Optional[str] = Field(default=UNSET, alias="type")
    last_updated: Optional[Date] = Field(default=UNSET, alias="lastUpdated")
    metadata: Optional[dict[str, Any]] = UNSET
    accepts: Optional[list[Accept]] = UNSET


class ResourceDict(TypedDict):
    resource: NotRequired[str]
    type_: NotRequired[str]
    last_updated: NotRequired[Date]
    metadata: NotRequired[dict[str, Any]]
    accepts: NotRequired[list[AcceptDict]]
