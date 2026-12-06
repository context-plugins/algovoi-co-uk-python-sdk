from __future__ import annotations

from typing import Any

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class Accept(SdkBaseModel):
    scheme: Optional[str] = UNSET
    network: Optional[str] = UNSET
    asset: Optional[str] = UNSET
    pay_to: Optional[str] = Field(default=UNSET, alias="payTo")
    max_amount_required: Optional[str] = Field(default=UNSET, alias="maxAmountRequired")
    max_timeout_seconds: Optional[int] = Field(default=UNSET, alias="maxTimeoutSeconds")
    mime_type: Optional[str] = Field(default=UNSET, alias="mimeType")
    extra: Optional[dict[str, Any]] = UNSET


class AcceptDict(TypedDict):
    scheme: NotRequired[str]
    network: NotRequired[str]
    asset: NotRequired[str]
    pay_to: NotRequired[str]
    max_amount_required: NotRequired[str]
    max_timeout_seconds: NotRequired[int]
    mime_type: NotRequired[str]
    extra: NotRequired[dict[str, Any]]
