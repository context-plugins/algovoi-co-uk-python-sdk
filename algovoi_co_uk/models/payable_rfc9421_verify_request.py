from __future__ import annotations

from pydantic import ConfigDict
from typing_extensions import NotRequired, TypedDict

from ..core import SdkBaseModel


class PayableRfc9421VerifyRequest(SdkBaseModel):
    model_config = ConfigDict(extra="forbid")

    method: str
    authority: str
    path: str
    scheme: str = "https"
    headers: dict[str, str]
    body_b64: str = ""
    public_key_hex: str
    require_content_digest: bool = True
    mode: str = "rfc9421"


class PayableRfc9421VerifyRequestDict(TypedDict):
    method: str
    authority: str
    path: str
    scheme: NotRequired[str]
    headers: dict[str, str]
    body_b64: NotRequired[str]
    public_key_hex: str
    require_content_digest: NotRequired[bool]
    mode: NotRequired[str]
