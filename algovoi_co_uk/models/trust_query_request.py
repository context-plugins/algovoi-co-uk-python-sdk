from __future__ import annotations

from typing import Any

from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class TrustQueryRequest(SdkBaseModel):
    receipts: Optional[list[dict[str, Any]]] = UNSET


class TrustQueryRequestDict(TypedDict):
    receipts: NotRequired[list[dict[str, Any]]]
