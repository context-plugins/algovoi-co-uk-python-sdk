from __future__ import annotations

from typing import Any

from pydantic import ConfigDict
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class Ap2ConfirmResponse(SdkBaseModel):
    model_config = ConfigDict(extra="forbid")

    verified: bool
    access_token: Optional[str] = UNSET
    error: Optional[str] = UNSET
    settlement_attestation: Optional[dict[str, Any]] = UNSET
    settlement_attestation_jws: Optional[str] = UNSET


class Ap2ConfirmResponseDict(TypedDict):
    verified: bool
    access_token: NotRequired[str]
    error: NotRequired[str]
    settlement_attestation: NotRequired[dict[str, Any]]
    settlement_attestation_jws: NotRequired[str]
