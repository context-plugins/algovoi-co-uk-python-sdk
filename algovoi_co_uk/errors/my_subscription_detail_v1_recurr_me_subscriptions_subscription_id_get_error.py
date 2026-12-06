from __future__ import annotations

from dataclasses import dataclass
from typing import Final, TypeAlias

from ..core import ErrorMapper, RawError, decode_json
from ..models.http_validation_error import HttpValidationError

MySubscriptionDetailV1RecurrMeSubscriptionsSubscriptionIdGetErrorBody: TypeAlias = HttpValidationError | RawError


@dataclass(frozen=True, slots=True)
class _MySubscriptionDetailV1RecurrMeSubscriptionsSubscriptionIdGetError:
    def map(
        self, status_code: int, content: bytes
    ) -> MySubscriptionDetailV1RecurrMeSubscriptionsSubscriptionIdGetErrorBody:
        match status_code:
            case 422:
                return decode_json[HttpValidationError](content)
            case _:
                return RawError(status_code, content)


my_subscription_detail_v1_recurr_me_subscriptions_subscription_id_get_error_mapper: Final[
    ErrorMapper[MySubscriptionDetailV1RecurrMeSubscriptionsSubscriptionIdGetErrorBody]
] = _MySubscriptionDetailV1RecurrMeSubscriptionsSubscriptionIdGetError()
