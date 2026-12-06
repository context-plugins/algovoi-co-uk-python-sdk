from __future__ import annotations

from pydantic import ConfigDict
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .intent_mandate import IntentMandate, IntentMandateDict


class Ap2IntentRequest(SdkBaseModel):
    """POST /ap2/intent — agent submits a signed IntentMandate."""

    model_config = ConfigDict(extra="forbid")

    mandate: IntentMandate
    """Represents the user's purchase intent.

    For human-present flows this contains the core shopping bounds. For human-not-present flows additional fields will
    be added in future spec versions.

    Spec source: ap2/types/mandate.py"""

    user_authorization: Optional[str] = UNSET
    """Optional base64url SD-JWT-VC authorizing the intent."""


class Ap2IntentRequestDict(TypedDict):
    mandate: IntentMandateDict
    user_authorization: NotRequired[str]
