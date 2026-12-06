from __future__ import annotations

from uuid import UUID

from pydantic import ConfigDict
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .enums.mandate_chain_status import MandateChainStatusOrStr


class Ap2StatusResponse(SdkBaseModel):
    """GET /ap2/status/{cart_id}"""

    model_config = ConfigDict(extra="forbid")

    cart_id: str
    intent_id: Optional[UUID] = UNSET
    mandate_chain_status: MandateChainStatusOrStr
    network: Optional[str] = UNSET
    tx_id: Optional[str] = UNSET
    expires_at: Optional[str] = UNSET


class Ap2StatusResponseDict(TypedDict):
    cart_id: str
    intent_id: NotRequired[UUID]
    mandate_chain_status: MandateChainStatusOrStr
    network: NotRequired[str]
    tx_id: NotRequired[str]
    expires_at: NotRequired[str]
