from __future__ import annotations

from typing_extensions import TypedDict

from ..core import SdkBaseModel


class ActionRefResponse(SdkBaseModel):
    action_ref: str
    canonical_json: str
    sha256_hex: str
    spec_ref: str
    canonicalization: str
    implementations_attested: int
    attestation_ref: str


class ActionRefResponseDict(TypedDict):
    action_ref: str
    canonical_json: str
    sha256_hex: str
    spec_ref: str
    canonicalization: str
    implementations_attested: int
    attestation_ref: str
