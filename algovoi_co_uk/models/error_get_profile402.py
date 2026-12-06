from __future__ import annotations

from typing import Any

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .accept import Accept, AcceptDict


class ErrorGetProfile402(SdkBaseModel):
    x402_version: Optional[int] = Field(default=UNSET, alias="x402Version")
    accepts: Optional[list[Accept]] = UNSET
    error: Optional[str] = UNSET
    paid_with: Optional[dict[str, Any]] = Field(default=UNSET, alias="paidWith")


class ErrorGetProfile402Dict(TypedDict):
    x402_version: NotRequired[int]
    accepts: NotRequired[list[AcceptDict]]
    error: NotRequired[str]
    paid_with: NotRequired[dict[str, Any]]
