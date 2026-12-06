from __future__ import annotations

from typing import Any

from pydantic import ConfigDict
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class PayableReceiptVerifyRequest(SdkBaseModel):
    model_config = ConfigDict(extra="forbid")

    jws: str
    expected_payment_hash: Optional[str] = UNSET
    receipt_required: bool = False
    jwks: Optional[dict[str, Any]] = UNSET


class PayableReceiptVerifyRequestDict(TypedDict):
    jws: str
    expected_payment_hash: NotRequired[str]
    receipt_required: NotRequired[bool]
    jwks: NotRequired[dict[str, Any]]
