from __future__ import annotations

from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .resource import Resource, ResourceDict


class DiscoveryResourcesResponse(SdkBaseModel):
    resources: Optional[list[Resource]] = UNSET
    count: Optional[int] = UNSET
    description: Optional[str] = UNSET


class DiscoveryResourcesResponseDict(TypedDict):
    resources: NotRequired[list[ResourceDict]]
    count: NotRequired[int]
    description: NotRequired[str]
