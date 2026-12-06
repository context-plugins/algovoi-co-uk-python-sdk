from __future__ import annotations

from typing_extensions import TypedDict

from ..core import SdkBaseModel


class PayoutCreate(SdkBaseModel):
    to_address: str
    """Destination wallet address"""

    amount: float
    """Amount in major currency units, e.g. 9.90"""

    currency: str
    """ISO 4217 — must be USD for now"""

    network: str
    """Target chain, e.g. algorand_mainnet"""

    reference: str
    """Caller idempotency key"""


class PayoutCreateDict(TypedDict):
    to_address: str
    amount: float
    currency: str
    network: str
    reference: str
