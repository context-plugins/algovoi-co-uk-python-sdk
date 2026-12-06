from __future__ import annotations

from typing import Any

from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class TrustQueryResponse(SdkBaseModel):
    trust_outcome: str
    composite_hash: str
    receipt_count: int
    ctq_response: Optional[dict[str, Any]] = UNSET
    ctq_response_jws: Optional[str] = UNSET


class TrustQueryResponseDict(TypedDict):
    trust_outcome: str
    composite_hash: str
    receipt_count: int
    ctq_response: NotRequired[dict[str, Any]]
    ctq_response_jws: NotRequired[str]
