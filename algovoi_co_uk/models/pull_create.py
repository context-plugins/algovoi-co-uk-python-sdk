from __future__ import annotations

from uuid import UUID

from pydantic import ConfigDict
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class PullCreate(SdkBaseModel):
    """POST /v1/recurring/pulls request body — manual pull trigger."""

    model_config = ConfigDict(extra="forbid")

    authority_id: UUID
    amount_minor: int
    note: Optional[str] = UNSET


class PullCreateDict(TypedDict):
    authority_id: UUID
    amount_minor: int
    note: NotRequired[str]
