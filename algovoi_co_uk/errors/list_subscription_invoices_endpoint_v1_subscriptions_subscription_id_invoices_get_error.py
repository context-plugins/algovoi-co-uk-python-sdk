from __future__ import annotations

from dataclasses import dataclass
from typing import Final, TypeAlias

from ..core import ErrorMapper, RawError, decode_json
from ..models.http_validation_error import HttpValidationError

ListSubscriptionInvoicesEndpointV1SubscriptionsSubscriptionIdInvoicesGetErrorBody: TypeAlias = (
    HttpValidationError | RawError
)


@dataclass(frozen=True, slots=True)
class _ListSubscriptionInvoicesEndpointV1SubscriptionsSubscriptionIdInvoicesGetError:
    def map(
        self, status_code: int, content: bytes
    ) -> ListSubscriptionInvoicesEndpointV1SubscriptionsSubscriptionIdInvoicesGetErrorBody:
        match status_code:
            case 422:
                return decode_json[HttpValidationError](content)
            case _:
                return RawError(status_code, content)


list_subscription_invoices_endpoint_v1_subscriptions_subscription_id_invoices_get_error_mapper: Final[
    ErrorMapper[ListSubscriptionInvoicesEndpointV1SubscriptionsSubscriptionIdInvoicesGetErrorBody]
] = _ListSubscriptionInvoicesEndpointV1SubscriptionsSubscriptionIdInvoicesGetError()
