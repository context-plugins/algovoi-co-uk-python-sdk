from __future__ import annotations

from typing import Any
from uuid import UUID

from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, RFC3339DateTime, SdkBaseModel
from .enums.cadence import CadenceOrStr
from .enums.cycle_anchor import CycleAnchorOrStr
from .enums.fx_lock_policy import FxLockPolicyOrStr
from .enums.status_subscription_response import StatusSubscriptionResponseOrStr


class SubscriptionResponse(SdkBaseModel):
    id: UUID
    tenant_id: UUID
    customer_id: UUID
    amount_minor: int
    currency: str
    chain: str
    receiver_address: str
    cadence: CadenceOrStr
    custom_interval_days: int
    billing_anchor_day: int
    billing_timezone: str
    next_due_at: RFC3339DateTime
    cycle_anchor: CycleAnchorOrStr
    status: StatusSubscriptionResponseOrStr
    paused_at: RFC3339DateTime
    cancelled_at: RFC3339DateTime
    cancel_at_period_end: bool
    notify_channels: list[str]
    notify_lead_hours: int
    failed_payment_policy: dict[str, Any]
    fx_lock_policy: FxLockPolicyOrStr
    cancel_url: Optional[str] = UNSET
    metadata: dict[str, Any]
    created_at: RFC3339DateTime


class SubscriptionResponseDict(TypedDict):
    id: UUID
    tenant_id: UUID
    customer_id: UUID
    amount_minor: int
    currency: str
    chain: str
    receiver_address: str
    cadence: CadenceOrStr
    custom_interval_days: int
    billing_anchor_day: int
    billing_timezone: str
    next_due_at: RFC3339DateTime
    cycle_anchor: CycleAnchorOrStr
    status: StatusSubscriptionResponseOrStr
    paused_at: RFC3339DateTime
    cancelled_at: RFC3339DateTime
    cancel_at_period_end: bool
    notify_channels: list[str]
    notify_lead_hours: int
    failed_payment_policy: dict[str, Any]
    fx_lock_policy: FxLockPolicyOrStr
    cancel_url: NotRequired[str]
    metadata: dict[str, Any]
    created_at: RFC3339DateTime
