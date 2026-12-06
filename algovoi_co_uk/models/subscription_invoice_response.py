from __future__ import annotations

from uuid import UUID

from typing_extensions import TypedDict

from ..core import RFC3339DateTime, SdkBaseModel
from .enums.status_algo_voi_gateway_recurr_api import StatusAlgoVoiGatewayRecurrApiOrStr


class SubscriptionInvoiceResponse(SdkBaseModel):
    id: UUID
    subscription_id: UUID
    amount_minor_at_send: int
    currency_at_send: str
    fx_rate_at_send: str
    crypto_amount_microunits_expected: int
    due_at: RFC3339DateTime
    payment_link_token: str
    link_sent_at: RFC3339DateTime
    paid_at: RFC3339DateTime
    paid_amount_microunits: int
    paid_tx_id: str
    status: StatusAlgoVoiGatewayRecurrApiOrStr
    attempts: int
    created_at: RFC3339DateTime


class SubscriptionInvoiceResponseDict(TypedDict):
    id: UUID
    subscription_id: UUID
    amount_minor_at_send: int
    currency_at_send: str
    fx_rate_at_send: str
    crypto_amount_microunits_expected: int
    due_at: RFC3339DateTime
    payment_link_token: str
    link_sent_at: RFC3339DateTime
    paid_at: RFC3339DateTime
    paid_amount_microunits: int
    paid_tx_id: str
    status: StatusAlgoVoiGatewayRecurrApiOrStr
    attempts: int
    created_at: RFC3339DateTime
