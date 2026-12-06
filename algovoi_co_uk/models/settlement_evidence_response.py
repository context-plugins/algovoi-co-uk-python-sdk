from __future__ import annotations

from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .chain_binding import ChainBinding, ChainBindingDict


class SettlementEvidenceResponse(SdkBaseModel):
    """Status of chain-evidence capture for a settled payment."""

    settled_payment_ref: str
    status: str
    network: Optional[str] = UNSET
    round: Optional[int] = UNSET
    captured_at: Optional[str] = UNSET
    last_error: Optional[str] = UNSET
    chain_binding: Optional[ChainBinding] = UNSET


class SettlementEvidenceResponseDict(TypedDict):
    settled_payment_ref: str
    status: str
    network: NotRequired[str]
    round: NotRequired[int]
    captured_at: NotRequired[str]
    last_error: NotRequired[str]
    chain_binding: NotRequired[ChainBindingDict]
