from __future__ import annotations

from dataclasses import dataclass
from typing import Final, TypeAlias

from ..core import ErrorMapper, RawError, decode_json
from ..models.http_validation_error import HttpValidationError

CreateSubscriptionEndpointV1SubscriptionsPostErrorBody: TypeAlias = HttpValidationError | RawError


@dataclass(frozen=True, slots=True)
class _CreateSubscriptionEndpointV1SubscriptionsPostError:
    def map(self, status_code: int, content: bytes) -> CreateSubscriptionEndpointV1SubscriptionsPostErrorBody:
        match status_code:
            case 422:
                return decode_json[HttpValidationError](content)
            case _:
                return RawError(status_code, content)


create_subscription_endpoint_v1_subscriptions_post_error_mapper: Final[
    ErrorMapper[CreateSubscriptionEndpointV1SubscriptionsPostErrorBody]
] = _CreateSubscriptionEndpointV1SubscriptionsPostError()
