from __future__ import annotations

from pydantic import ConfigDict
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, RFC3339DateTime, SdkBaseModel


class AuthorityResumeRequest(SdkBaseModel):
    """POST /v1/recurring/authorities/{id}/resume request body."""

    model_config = ConfigDict(extra="forbid")

    next_cycle_due_at: Optional[RFC3339DateTime] = UNSET


class AuthorityResumeRequestDict(TypedDict):
    next_cycle_due_at: NotRequired[RFC3339DateTime]
