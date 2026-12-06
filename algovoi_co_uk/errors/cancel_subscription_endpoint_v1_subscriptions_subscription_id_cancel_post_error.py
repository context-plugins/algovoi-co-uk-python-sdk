from __future__ import annotations

from dataclasses import dataclass
from typing import Final, TypeAlias

from ..core import ErrorMapper, RawError, decode_json
from ..models.http_validation_error import HttpValidationError

CancelSubscriptionEndpointV1SubscriptionsSubscriptionIdCancelPostErrorBody: TypeAlias = HttpValidationError | RawError


@dataclass(frozen=True, slots=True)
class _CancelSubscriptionEndpointV1SubscriptionsSubscriptionIdCancelPostError:
    def map(
        self, status_code: int, content: bytes
    ) -> CancelSubscriptionEndpointV1SubscriptionsSubscriptionIdCancelPostErrorBody:
        match status_code:
            case 422:
                return decode_json[HttpValidationError](content)
            case _:
                return RawError(status_code, content)


cancel_subscription_endpoint_v1_subscriptions_subscription_id_cancel_post_error_mapper: Final[
    ErrorMapper[CancelSubscriptionEndpointV1SubscriptionsSubscriptionIdCancelPostErrorBody]
] = _CancelSubscriptionEndpointV1SubscriptionsSubscriptionIdCancelPostError()
