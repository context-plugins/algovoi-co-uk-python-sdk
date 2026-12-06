from __future__ import annotations

from typing import Any

from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class VerifyResponseAlgoVoiGatewayX402Api(SdkBaseModel):
    verified: bool
    error: Optional[str] = UNSET
    access_token: Optional[str] = UNSET
    settlement_attestation: Optional[dict[str, Any]] = UNSET
    settlement_attestation_jws: Optional[str] = UNSET


class VerifyResponseAlgoVoiGatewayX402ApiDict(TypedDict):
    verified: bool
    error: NotRequired[str]
    access_token: NotRequired[str]
    settlement_attestation: NotRequired[dict[str, Any]]
    settlement_attestation_jws: NotRequired[str]
