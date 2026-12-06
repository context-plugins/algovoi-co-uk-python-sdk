from __future__ import annotations

from uuid import UUID

from pydantic import ConfigDict
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class Ap2PayResponse(SdkBaseModel):
    """x402-style payment challenge returned to the agent.

    For AlgoVoi crypto payments, this echoes the crypto extension data (network, receiver, amount_microunits) so the
    agent can submit an on-chain transaction. The cart_mandate_hash is the RFC 8785 JCS hash of CartContents — the agent
    MUST include this in the tx note field for on-chain anchoring (enforced by the facilitator verify step)."""

    model_config = ConfigDict(extra="forbid")

    payment_id: Optional[UUID] = UNSET
    network: str
    receiver: str
    amount_microunits: int
    price_token: str
    payment_reference: str
    cart_mandate_hash: Optional[str] = UNSET


class Ap2PayResponseDict(TypedDict):
    payment_id: NotRequired[UUID]
    network: str
    receiver: str
    amount_microunits: int
    price_token: str
    payment_reference: str
    cart_mandate_hash: NotRequired[str]
