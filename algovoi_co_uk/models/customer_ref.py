from __future__ import annotations

from typing import Any

from pydantic import EmailStr
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class CustomerRef(SdkBaseModel):
    """Embedded customer ref accepted by subscription create. Either email or wallet_address is required; both is
    fine."""

    email: Optional[EmailStr] = UNSET
    wallet_address: Optional[str] = UNSET
    metadata: Optional[dict[str, Any]] = UNSET


class CustomerRefDict(TypedDict):
    email: NotRequired[EmailStr]
    wallet_address: NotRequired[str]
    metadata: NotRequired[dict[str, Any]]
