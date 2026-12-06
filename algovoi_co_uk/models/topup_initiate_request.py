from __future__ import annotations

from typing_extensions import TypedDict

from ..core import SdkBaseModel


class TopupInitiateRequest(SdkBaseModel):
    amount_minor: int
    """Top-up amount in GBP pence"""

    return_url: str
    """URL to redirect after PayPal approval"""

    cancel_url: str
    """URL to redirect on cancellation"""


class TopupInitiateRequestDict(TypedDict):
    amount_minor: int
    return_url: str
    cancel_url: str
