from __future__ import annotations

from typing import Any

from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class Ap2VerifyRequest(SdkBaseModel):
    mandate: dict[str, Any]
    merchant_id: Optional[str] = UNSET
    tenant_id: Optional[str] = UNSET


class Ap2VerifyRequestDict(TypedDict):
    mandate: dict[str, Any]
    merchant_id: NotRequired[str]
    tenant_id: NotRequired[str]
