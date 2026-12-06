from __future__ import annotations

from uuid import UUID

from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class MandatePayRequest(SdkBaseModel):
    tenant_id: UUID
    """UUID of the merchant tenant"""

    resource_id: UUID
    """UUID of the resource to pay for"""

    max_amount_minor: int = 0
    """Agent-supplied spending ceiling in GBP pence (self-guard). 0 = no agent cap (mandate's own balance/period cap
    still applies)."""

    description: Optional[str] = UNSET
    """Optional human-readable label for the charge ledger"""


class MandatePayRequestDict(TypedDict):
    tenant_id: UUID
    resource_id: UUID
    max_amount_minor: NotRequired[int]
    description: NotRequired[str]
