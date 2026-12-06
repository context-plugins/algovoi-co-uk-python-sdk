from __future__ import annotations

from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class HostedAuthMerchant(SdkBaseModel):
    """Subset of merchant info safe to expose on a public endpoint."""

    name: str
    """Merchant display name"""

    logo_url: Optional[str] = UNSET
    """Merchant logo, if uploaded"""

    brand_primary_color: Optional[str] = UNSET
    """Hex colour, e.g. #3b82f6"""

    contact_email: Optional[str] = UNSET
    """Customer support contact"""


class HostedAuthMerchantDict(TypedDict):
    name: str
    logo_url: NotRequired[str]
    brand_primary_color: NotRequired[str]
    contact_email: NotRequired[str]
