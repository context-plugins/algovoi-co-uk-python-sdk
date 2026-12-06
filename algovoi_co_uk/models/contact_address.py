from __future__ import annotations

from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class ContactAddress(SdkBaseModel):
    """Subset of W3C ContactAddress used by AP2 for shipping + payer info.

    Spec: https://www.w3.org/TR/contact-picker/#contactaddress"""

    country: Optional[str] = UNSET
    address_line: Optional[list[str]] = UNSET
    region: Optional[str] = UNSET
    city: Optional[str] = UNSET
    dependent_locality: Optional[str] = UNSET
    postal_code: Optional[str] = UNSET
    sorting_code: Optional[str] = UNSET
    organization: Optional[str] = UNSET
    recipient: Optional[str] = UNSET
    phone: Optional[str] = UNSET


class ContactAddressDict(TypedDict):
    country: NotRequired[str]
    address_line: NotRequired[list[str]]
    region: NotRequired[str]
    city: NotRequired[str]
    dependent_locality: NotRequired[str]
    postal_code: NotRequired[str]
    sorting_code: NotRequired[str]
    organization: NotRequired[str]
    recipient: NotRequired[str]
    phone: NotRequired[str]
