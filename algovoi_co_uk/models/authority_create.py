from __future__ import annotations

from typing import Any
from uuid import UUID

from pydantic import ConfigDict
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class AuthorityCreate(SdkBaseModel):
    """POST /v1/recurring/authorities request body."""

    model_config = ConfigDict(extra="forbid")

    subscription_id: UUID
    chain: str
    customer_wallet_address: str
    cap_amount_minor: int
    cap_period_seconds: int
    per_cycle_amount_minor: int
    asset: str = "USDC"
    metadata: Optional[dict[str, Any]] = UNSET


class AuthorityCreateDict(TypedDict):
    subscription_id: UUID
    chain: str
    customer_wallet_address: str
    cap_amount_minor: int
    cap_period_seconds: int
    per_cycle_amount_minor: int
    asset: NotRequired[str]
    metadata: NotRequired[dict[str, Any]]
