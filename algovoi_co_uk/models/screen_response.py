from __future__ import annotations

from typing import Any

from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .enums.recipient_kyb_status import RecipientKybStatusOrStr
from .enums.risk_tier import RiskTierOrStr
from .enums.verdict import VerdictOrStr


class ScreenResponse(SdkBaseModel):
    verdict: VerdictOrStr
    sanctions_clear: bool
    recipient_kyb_status: RecipientKybStatusOrStr
    risk_tier: RiskTierOrStr
    reasons: list[str]
    screened_at: str
    verdict_id: str
    network_normalised: str
    tipping_off_notice: (
        str
    ) = "Reasons are intentionally generic. We do not disclose which sanctions list (if any) matched — SAMLA 2018 s.20."
    action_ref: Optional[str] = UNSET
    compliance_receipt: Optional[dict[str, Any]] = UNSET
    compliance_receipt_jws: Optional[str] = UNSET
    compliance_receipt_pef: Optional[dict[str, Any]] = UNSET
    compliance_basis_ref: Optional[str] = UNSET
    compliance_basis_binding_ref: Optional[str] = UNSET
    compliance_basis_evidence: Optional[dict[str, Any]] = UNSET
    request_signature_verified: Optional[bool] = UNSET
    request_signature_keyid: Optional[str] = UNSET
    request_signer_identity_anchored: Optional[bool] = UNSET


class ScreenResponseDict(TypedDict):
    verdict: VerdictOrStr
    sanctions_clear: bool
    recipient_kyb_status: RecipientKybStatusOrStr
    risk_tier: RiskTierOrStr
    reasons: list[str]
    screened_at: str
    verdict_id: str
    network_normalised: str
    tipping_off_notice: NotRequired[str]
    action_ref: NotRequired[str]
    compliance_receipt: NotRequired[dict[str, Any]]
    compliance_receipt_jws: NotRequired[str]
    compliance_receipt_pef: NotRequired[dict[str, Any]]
    compliance_basis_ref: NotRequired[str]
    compliance_basis_binding_ref: NotRequired[str]
    compliance_basis_evidence: NotRequired[dict[str, Any]]
    request_signature_verified: NotRequired[bool]
    request_signature_keyid: NotRequired[str]
    request_signer_identity_anchored: NotRequired[bool]
