from __future__ import annotations

from uuid import UUID

from pydantic import ConfigDict
from typing_extensions import TypedDict

from ..core import SdkBaseModel


class Ap2ConfirmRequest(SdkBaseModel):
    """POST /ap2/confirm — agent confirms on-chain tx_id."""

    model_config = ConfigDict(extra="forbid")

    payment_id: UUID
    tx_id: str
    network: str


class Ap2ConfirmRequestDict(TypedDict):
    payment_id: UUID
    tx_id: str
    network: str
