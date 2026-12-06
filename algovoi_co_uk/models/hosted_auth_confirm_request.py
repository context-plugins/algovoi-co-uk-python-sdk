from __future__ import annotations

from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, RFC3339DateTime, SdkBaseModel


class HostedAuthConfirmRequest(SdkBaseModel):
    on_chain_address: str
    on_chain_tx_id: Optional[str] = UNSET
    first_cycle_due_at: Optional[RFC3339DateTime] = UNSET


class HostedAuthConfirmRequestDict(TypedDict):
    on_chain_address: str
    on_chain_tx_id: NotRequired[str]
    first_cycle_due_at: NotRequired[RFC3339DateTime]
