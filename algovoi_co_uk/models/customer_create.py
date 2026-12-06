from __future__ import annotations

from typing import Any

from pydantic import ConfigDict, EmailStr
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class CustomerCreate(SdkBaseModel):
    model_config = ConfigDict(extra="forbid")

    email: Optional[EmailStr] = UNSET
    wallet_address: Optional[str] = UNSET
    metadata: Optional[dict[str, Any]] = UNSET


class CustomerCreateDict(TypedDict):
    email: NotRequired[EmailStr]
    wallet_address: NotRequired[str]
    metadata: NotRequired[dict[str, Any]]
