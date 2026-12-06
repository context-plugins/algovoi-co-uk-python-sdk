from __future__ import annotations

from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class ReceiptVerifyResponseAlgoVoiPayableCorePayableIdentityApi(SdkBaseModel):
    """Verification result."""

    verified: bool
    error_code: Optional[str] = UNSET
    error_message: Optional[str] = UNSET
    error_field: Optional[str] = UNSET
    screen_result: Optional[str] = UNSET
    settlement_status: Optional[str] = UNSET
    canon_version: Optional[str] = UNSET
    alg: Optional[str] = UNSET
    kid: Optional[str] = UNSET
    screen_provider_did: Optional[str] = UNSET
    payer_ref: Optional[str] = UNSET
    payment_hash: Optional[str] = UNSET
    service_id: Optional[str] = UNSET
    request_hash: Optional[str] = UNSET
    response_hash: Optional[str] = UNSET


class ReceiptVerifyResponseAlgoVoiPayableCorePayableIdentityApiDict(TypedDict):
    verified: bool
    error_code: NotRequired[str]
    error_message: NotRequired[str]
    error_field: NotRequired[str]
    screen_result: NotRequired[str]
    settlement_status: NotRequired[str]
    canon_version: NotRequired[str]
    alg: NotRequired[str]
    kid: NotRequired[str]
    screen_provider_did: NotRequired[str]
    payer_ref: NotRequired[str]
    payment_hash: NotRequired[str]
    service_id: NotRequired[str]
    request_hash: NotRequired[str]
    response_hash: NotRequired[str]
