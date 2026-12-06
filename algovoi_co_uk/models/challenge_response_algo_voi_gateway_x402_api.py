from __future__ import annotations

from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class ChallengeResponseAlgoVoiGatewayX402Api(SdkBaseModel):
    resource_id: str
    network: str
    receiver: str
    amount_microalgos: int
    payment_reference: str
    price_token: Optional[str] = UNSET
    note_binding_required: bool = False
    note_prefix: Optional[str] = UNSET


class ChallengeResponseAlgoVoiGatewayX402ApiDict(TypedDict):
    resource_id: str
    network: str
    receiver: str
    amount_microalgos: int
    payment_reference: str
    price_token: NotRequired[str]
    note_binding_required: NotRequired[bool]
    note_prefix: NotRequired[str]
