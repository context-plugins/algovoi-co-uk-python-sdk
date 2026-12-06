from __future__ import annotations

from typing import Any
from uuid import UUID

from typing_extensions import TypedDict

from ..core import RFC3339DateTime, SdkBaseModel
from .enums.status_algo_voi_gateway_recurring_api import StatusAlgoVoiGatewayRecurringApiOrStr


class AuthorityResponse(SdkBaseModel):
    """Standard authority response. Returned by GET / POST creates."""

    id: UUID
    tenant_id: UUID
    subscription_id: UUID
    chain: str
    customer_wallet_address: str
    on_chain_address: str
    cap_amount_minor: int
    cap_period_seconds: int
    per_cycle_amount_minor: int
    asset: str
    facilitator_address: str
    merchant_payout_address: str
    status: StatusAlgoVoiGatewayRecurringApiOrStr
    cap_remaining_minor: int
    cycles_pulled: int
    cycles_failed: int
    next_cycle_due_at: RFC3339DateTime
    last_pull_at: RFC3339DateTime
    last_error: str
    created_at: RFC3339DateTime
    activated_at: RFC3339DateTime
    revoked_at: RFC3339DateTime
    expires_at: RFC3339DateTime
    metadata: dict[str, Any]


class AuthorityResponseDict(TypedDict):
    id: UUID
    tenant_id: UUID
    subscription_id: UUID
    chain: str
    customer_wallet_address: str
    on_chain_address: str
    cap_amount_minor: int
    cap_period_seconds: int
    per_cycle_amount_minor: int
    asset: str
    facilitator_address: str
    merchant_payout_address: str
    status: StatusAlgoVoiGatewayRecurringApiOrStr
    cap_remaining_minor: int
    cycles_pulled: int
    cycles_failed: int
    next_cycle_due_at: RFC3339DateTime
    last_pull_at: RFC3339DateTime
    last_error: str
    created_at: RFC3339DateTime
    activated_at: RFC3339DateTime
    revoked_at: RFC3339DateTime
    expires_at: RFC3339DateTime
    metadata: dict[str, Any]
