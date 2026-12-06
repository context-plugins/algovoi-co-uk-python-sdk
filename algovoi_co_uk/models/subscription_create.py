from __future__ import annotations

from typing import Any
from uuid import UUID

from pydantic import ConfigDict
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, RFC3339DateTime, SdkBaseModel
from .customer_ref import CustomerRef, CustomerRefDict
from .enums.cadence import CadenceOrStr
from .enums.cycle_anchor import CycleAnchor, CycleAnchorOrStr
from .enums.fx_lock_policy import FxLockPolicy, FxLockPolicyOrStr
from .failed_payment_policy import FailedPaymentPolicy, FailedPaymentPolicyDict


class SubscriptionCreate(SdkBaseModel):
    """Request body for POST /v1/subscriptions."""

    model_config = ConfigDict(extra="forbid")

    customer_id: Optional[UUID] = UNSET
    customer: Optional[CustomerRef] = UNSET
    amount: float
    """Major-units fiat (e.g. 49.99 GBP) or USDC."""

    currency: str
    """ISO 4217 (3-letter) or 'USDC'."""

    chain: Optional[str] = UNSET
    """Override tenant's default network for this sub."""

    cadence: CadenceOrStr
    custom_interval_days: Optional[int] = UNSET
    billing_anchor_day: Optional[int] = UNSET
    billing_timezone: str = "UTC"
    cycle_anchor: CycleAnchorOrStr = CycleAnchor.ANNIVERSARY
    starts_at: Optional[RFC3339DateTime] = UNSET
    """First due date. Defaults to NOW() + cadence."""

    notify_channels: Optional[list[str]] = UNSET
    notify_lead_hours: int = 72
    failed_payment_policy: Optional[FailedPaymentPolicy] = UNSET
    fx_lock_policy: FxLockPolicyOrStr = FxLockPolicy.SEND
    cancel_at_period_end: bool = False
    consent_terms_version: Optional[str] = UNSET
    consent_scope: Optional[dict[str, Any]] = UNSET
    metadata: Optional[dict[str, Any]] = UNSET


class SubscriptionCreateDict(TypedDict):
    customer_id: NotRequired[UUID]
    customer: NotRequired[CustomerRefDict]
    amount: float
    currency: str
    chain: NotRequired[str]
    cadence: CadenceOrStr
    custom_interval_days: NotRequired[int]
    billing_anchor_day: NotRequired[int]
    billing_timezone: NotRequired[str]
    cycle_anchor: NotRequired[CycleAnchorOrStr]
    starts_at: NotRequired[RFC3339DateTime]
    notify_channels: NotRequired[list[str]]
    notify_lead_hours: NotRequired[int]
    failed_payment_policy: NotRequired[FailedPaymentPolicyDict]
    fx_lock_policy: NotRequired[FxLockPolicyOrStr]
    cancel_at_period_end: NotRequired[bool]
    consent_terms_version: NotRequired[str]
    consent_scope: NotRequired[dict[str, Any]]
    metadata: NotRequired[dict[str, Any]]
