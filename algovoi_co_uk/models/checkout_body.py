from __future__ import annotations

from typing_extensions import NotRequired, TypedDict

from ..core import SdkBaseModel


class CheckoutBody(SdkBaseModel):
    package: str
    email: str
    accepted_terms: bool = False
    network: str = ""
    term: str = "perpetual"


class CheckoutBodyDict(TypedDict):
    package: str
    email: str
    accepted_terms: NotRequired[bool]
    network: NotRequired[str]
    term: NotRequired[str]
