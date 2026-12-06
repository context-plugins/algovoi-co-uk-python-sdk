from __future__ import annotations

from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class ProvisionRequest(SdkBaseModel):
    license_key: str
    fed_pub_b64: str
    namespace: str
    federation_id: Optional[str] = UNSET
    ttl_secs: int = 157680000


class ProvisionRequestDict(TypedDict):
    license_key: str
    fed_pub_b64: str
    namespace: str
    federation_id: NotRequired[str]
    ttl_secs: NotRequired[int]
