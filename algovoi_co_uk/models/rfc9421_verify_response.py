from __future__ import annotations

from typing import Any

from typing_extensions import TypedDict

from ..core import SdkBaseModel


class Rfc9421VerifyResponse(SdkBaseModel):
    valid: bool
    signature_valid: bool
    content_digest_valid: bool
    signing_base: str
    covered_components: list[str]
    parameters: dict[str, Any]
    label: str
    errors: list[str]
    spec_ref: str
    digest_spec_ref: str


class Rfc9421VerifyResponseDict(TypedDict):
    valid: bool
    signature_valid: bool
    content_digest_valid: bool
    signing_base: str
    covered_components: list[str]
    parameters: dict[str, Any]
    label: str
    errors: list[str]
    spec_ref: str
    digest_spec_ref: str
