from __future__ import annotations

from pydantic import ConfigDict
from typing_extensions import NotRequired, TypedDict

from ..core import SdkBaseModel


class PayableUrlScreenRequest(SdkBaseModel):
    model_config = ConfigDict(extra="forbid")

    url: str
    follow_redirects: bool = True
    do_tls: bool = True
    do_rdap: bool = True


class PayableUrlScreenRequestDict(TypedDict):
    url: str
    follow_redirects: NotRequired[bool]
    do_tls: NotRequired[bool]
    do_rdap: NotRequired[bool]
