from __future__ import annotations

from pydantic import ConfigDict
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, RFC3339DateTime, SdkBaseModel


class AuthorityConfirmRequest(SdkBaseModel):
    """POST /v1/recurring/authorities/{id}/confirm request body.

    Submitted after the customer signs the on-chain authorisation. Carries the on-chain identifier (e.g. ``app:12345``
    for Algorand)."""

    model_config = ConfigDict(extra="forbid")

    on_chain_address: str
    first_cycle_due_at: Optional[RFC3339DateTime] = UNSET


class AuthorityConfirmRequestDict(TypedDict):
    on_chain_address: str
    first_cycle_due_at: NotRequired[RFC3339DateTime]
