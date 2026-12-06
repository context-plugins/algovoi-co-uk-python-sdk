from __future__ import annotations

from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class DynamicPaymentLinkCreate(SdkBaseModel):
    amount: float
    """Amount in major currency units, e.g. 49.99 for £49.99"""

    currency: str
    """ISO 4217 currency code, e.g. GBP"""

    label: str
    """Item / order description shown on the checkout page"""

    preferred_network: Optional[str] = UNSET
    """Force a specific network, e.g. 'algorand_mainnet'. Defaults to the tenant's first configured network."""

    redirect_url: Optional[str] = UNSET
    """URL to redirect the buyer to after payment is confirmed"""

    expires_in_seconds: int = 86400
    """Link lifetime in seconds (60–86400). Default: 86400 (24 h)."""


class DynamicPaymentLinkCreateDict(TypedDict):
    amount: float
    currency: str
    label: str
    preferred_network: NotRequired[str]
    redirect_url: NotRequired[str]
    expires_in_seconds: NotRequired[int]
