from __future__ import annotations

from pydantic import ConfigDict
from typing_extensions import TypedDict

from ..core import SdkBaseModel
from .enums.status import StatusOrStr


class Ap2CartResponse(SdkBaseModel):
    model_config = ConfigDict(extra="forbid")

    cart_id: str
    status: StatusOrStr
    expires_at: str


class Ap2CartResponseDict(TypedDict):
    cart_id: str
    status: StatusOrStr
    expires_at: str
