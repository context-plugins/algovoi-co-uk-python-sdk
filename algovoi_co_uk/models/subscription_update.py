from __future__ import annotations

from typing import Any

from pydantic import ConfigDict
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .failed_payment_policy import FailedPaymentPolicy, FailedPaymentPolicyDict


class SubscriptionUpdate(SdkBaseModel):
    """PATCH-style partial update. Some fields (chain, currency, cadence) are deliberately immutable post-creation —
    change those by cancelling and creating a new subscription."""

    model_config = ConfigDict(extra="forbid")

    notify_channels: Optional[list[str]] = UNSET
    notify_lead_hours: Optional[int] = UNSET
    failed_payment_policy: Optional[FailedPaymentPolicy] = UNSET
    cancel_at_period_end: Optional[bool] = UNSET
    metadata: Optional[dict[str, Any]] = UNSET


class SubscriptionUpdateDict(TypedDict):
    notify_channels: NotRequired[list[str]]
    notify_lead_hours: NotRequired[int]
    failed_payment_policy: NotRequired[FailedPaymentPolicyDict]
    cancel_at_period_end: NotRequired[bool]
    metadata: NotRequired[dict[str, Any]]
