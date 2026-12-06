from __future__ import annotations

from typing_extensions import NotRequired, TypedDict

from ..core import RFC3339DateTime, SdkBaseModel


class VerifyResponse(SdkBaseModel):
    customer_jwt: str
    expires_at: RFC3339DateTime
    wallet_address: str
    chain: str
    tenant_count: int = 0


class VerifyResponseDict(TypedDict):
    customer_jwt: str
    expires_at: RFC3339DateTime
    wallet_address: str
    chain: str
    tenant_count: NotRequired[int]
