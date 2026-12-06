from __future__ import annotations

from dataclasses import dataclass
from typing import Final, TypeAlias

from ..core import ErrorMapper, RawError, decode_json
from ..models.http_validation_error import HttpValidationError

PauseSubscriptionEndpointV1SubscriptionsSubscriptionIdPausePostErrorBody: TypeAlias = HttpValidationError | RawError


@dataclass(frozen=True, slots=True)
class _PauseSubscriptionEndpointV1SubscriptionsSubscriptionIdPausePostError:
    def map(
        self, status_code: int, content: bytes
    ) -> PauseSubscriptionEndpointV1SubscriptionsSubscriptionIdPausePostErrorBody:
        match status_code:
            case 422:
                return decode_json[HttpValidationError](content)
            case _:
                return RawError(status_code, content)


pause_subscription_endpoint_v1_subscriptions_subscription_id_pause_post_error_mapper: Final[
    ErrorMapper[PauseSubscriptionEndpointV1SubscriptionsSubscriptionIdPausePostErrorBody]
] = _PauseSubscriptionEndpointV1SubscriptionsSubscriptionIdPausePostError()
