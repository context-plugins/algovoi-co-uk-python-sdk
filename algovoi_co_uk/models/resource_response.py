from __future__ import annotations

from uuid import UUID

from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .unions.asset_id import AssetId, AssetIdDict


class ResourceResponse(SdkBaseModel):
    id: UUID
    resource_id: str
    networks: list[str]
    amount_microunits: int
    asset_id: Optional[AssetId] = UNSET
    access_ttl_secs: int
    requirement_ttl_secs: int
    note_binding_required: bool
    is_active: bool
    price_microalgos: int = 1000000
    payment_network: str = "algorand_mainnet"
    price_fiat_cents: Optional[int] = UNSET
    price_fiat_currency: Optional[str] = UNSET


class ResourceResponseDict(TypedDict):
    id: UUID
    resource_id: str
    networks: list[str]
    amount_microunits: int
    asset_id: NotRequired[AssetIdDict]
    access_ttl_secs: int
    requirement_ttl_secs: int
    note_binding_required: bool
    is_active: bool
    price_microalgos: NotRequired[int]
    payment_network: NotRequired[str]
    price_fiat_cents: NotRequired[int]
    price_fiat_currency: NotRequired[str]
