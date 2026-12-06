from __future__ import annotations

from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class VerifyRequestAlgoVoiGatewayX402Api(SdkBaseModel):
    resource_id: str
    network: str
    tx_id: str
    price_token: Optional[str] = UNSET


class VerifyRequestAlgoVoiGatewayX402ApiDict(TypedDict):
    resource_id: str
    network: str
    tx_id: str
    price_token: NotRequired[str]
