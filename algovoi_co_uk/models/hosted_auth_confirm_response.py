from __future__ import annotations

from uuid import UUID

from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, RFC3339DateTime, SdkBaseModel


class HostedAuthConfirmResponse(SdkBaseModel):
    authority_id: UUID
    status: str
    on_chain_address: str
    activated_at: RFC3339DateTime
    redirect_url: Optional[str] = UNSET


class HostedAuthConfirmResponseDict(TypedDict):
    authority_id: UUID
    status: str
    on_chain_address: str
    activated_at: RFC3339DateTime
    redirect_url: NotRequired[str]
