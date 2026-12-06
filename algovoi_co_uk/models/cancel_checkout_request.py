from __future__ import annotations

from typing_extensions import TypedDict

from ..core import SdkBaseModel


class CancelCheckoutRequest(SdkBaseModel):
    """Body for POST /checkout/{token}/cancel (gateway-side).

    F5 security fix: the cancel endpoint now requires cancel_secret so that only the merchant (who received
    cancel_secret at link-creation time) can cancel a link programmatically. Customers use the in-browser 'abandon' flow
    which navigates them away without touching the backend."""

    cancel_secret: str


class CancelCheckoutRequestDict(TypedDict):
    cancel_secret: str
