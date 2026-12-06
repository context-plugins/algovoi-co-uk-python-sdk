from __future__ import annotations

from typing import Any

from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .authority_response import AuthorityResponse, AuthorityResponseDict


class AuthorityCreateResponse(SdkBaseModel):
    """POST /v1/recurring/authorities response.

    Wraps the server-recorded authority + the chain-specific payload the customer's wallet signs to land the
    authorisation on-chain."""

    authority: AuthorityResponse
    """Standard authority response. Returned by GET / POST creates."""

    customer_signing_payload: dict[str, Any]
    authorisation_url: Optional[str] = UNSET


class AuthorityCreateResponseDict(TypedDict):
    authority: AuthorityResponseDict
    customer_signing_payload: dict[str, Any]
    authorisation_url: NotRequired[str]
