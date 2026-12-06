from __future__ import annotations

from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class TokenRequest(SdkBaseModel):
    atb_zk_credential: Optional[str] = UNSET
    """Base64url ATB ZKP Phase 2 cert. Provide this OR federation_token."""

    federation_token: Optional[str] = UNSET
    """Pre-composed federation token from algovoi-federation-validator. Provide this OR atb_zk_credential. Requires
    FEDERATION_VALIDATOR_ENABLED=true."""

    spend_cap_usd: Optional[float] = UNSET
    """Per-session spend cap in USD. Defaults to 100.0. Set to 0 to allow dry-run session (no payments)."""

    ttl_secs: Optional[int] = UNSET
    """Session lifetime in seconds. Defaults to 3600. Max 86400 (24 h)."""


class TokenRequestDict(TypedDict):
    atb_zk_credential: NotRequired[str]
    federation_token: NotRequired[str]
    spend_cap_usd: NotRequired[float]
    ttl_secs: NotRequired[int]
