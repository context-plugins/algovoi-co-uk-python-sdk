from __future__ import annotations

from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class MppVerifyRequest(SdkBaseModel):
    tx_id: str
    network: str
    resource_id: str
    tenant_id: Optional[str] = UNSET


class MppVerifyRequestDict(TypedDict):
    tx_id: str
    network: str
    resource_id: str
    tenant_id: NotRequired[str]
