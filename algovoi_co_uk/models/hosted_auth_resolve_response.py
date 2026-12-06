from __future__ import annotations

from typing import Any
from uuid import UUID

from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, RFC3339DateTime, SdkBaseModel
from .hosted_auth_merchant import HostedAuthMerchant, HostedAuthMerchantDict


class HostedAuthResolveResponse(SdkBaseModel):
    authority_id: UUID
    chain: str
    cap_amount_minor: int
    cap_period_seconds: int
    per_cycle_amount_minor: int
    asset: str
    customer_wallet_address: str
    facilitator_address: str
    merchant_payout_address: str
    expires_at: RFC3339DateTime
    customer_signing_payload: dict[str, Any]
    merchant: HostedAuthMerchant
    """Subset of merchant info safe to expose on a public endpoint."""

    redirect_url: Optional[str] = UNSET


class HostedAuthResolveResponseDict(TypedDict):
    authority_id: UUID
    chain: str
    cap_amount_minor: int
    cap_period_seconds: int
    per_cycle_amount_minor: int
    asset: str
    customer_wallet_address: str
    facilitator_address: str
    merchant_payout_address: str
    expires_at: RFC3339DateTime
    customer_signing_payload: dict[str, Any]
    merchant: HostedAuthMerchantDict
    redirect_url: NotRequired[str]
