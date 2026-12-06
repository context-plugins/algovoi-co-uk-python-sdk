from __future__ import annotations

from typing import Any
from uuid import UUID

from pydantic import EmailStr
from typing_extensions import TypedDict

from ..core import RFC3339DateTime, SdkBaseModel


class CustomerResponse(SdkBaseModel):
    id: UUID
    tenant_id: UUID
    email: EmailStr
    wallet_address: str
    metadata: dict[str, Any]
    created_at: RFC3339DateTime
    deleted_at: RFC3339DateTime


class CustomerResponseDict(TypedDict):
    id: UUID
    tenant_id: UUID
    email: EmailStr
    wallet_address: str
    metadata: dict[str, Any]
    created_at: RFC3339DateTime
    deleted_at: RFC3339DateTime
