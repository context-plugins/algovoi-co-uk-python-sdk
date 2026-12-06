from __future__ import annotations

from dataclasses import dataclass
from typing import Final, TypeAlias

from ..core import ErrorMapper, RawError, decode_json
from ..models.http_validation_error import HttpValidationError

MySubscriptionCancelV1RecurrMeSubscriptionsSubscriptionIdCancelPostErrorBody: TypeAlias = HttpValidationError | RawError


@dataclass(frozen=True, slots=True)
class _MySubscriptionCancelV1RecurrMeSubscriptionsSubscriptionIdCancelPostError:
    def map(
        self, status_code: int, content: bytes
    ) -> MySubscriptionCancelV1RecurrMeSubscriptionsSubscriptionIdCancelPostErrorBody:
        match status_code:
            case 422:
                return decode_json[HttpValidationError](content)
            case _:
                return RawError(status_code, content)


my_subscription_cancel_v1_recurr_me_subscriptions_subscription_id_cancel_post_error_mapper: Final[
    ErrorMapper[MySubscriptionCancelV1RecurrMeSubscriptionsSubscriptionIdCancelPostErrorBody]
] = _MySubscriptionCancelV1RecurrMeSubscriptionsSubscriptionIdCancelPostError()
