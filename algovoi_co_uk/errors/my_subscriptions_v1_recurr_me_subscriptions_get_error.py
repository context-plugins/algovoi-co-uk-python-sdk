from __future__ import annotations

from dataclasses import dataclass
from typing import Final, TypeAlias

from ..core import ErrorMapper, RawError, decode_json
from ..models.http_validation_error import HttpValidationError

MySubscriptionsV1RecurrMeSubscriptionsGetErrorBody: TypeAlias = HttpValidationError | RawError


@dataclass(frozen=True, slots=True)
class _MySubscriptionsV1RecurrMeSubscriptionsGetError:
    def map(self, status_code: int, content: bytes) -> MySubscriptionsV1RecurrMeSubscriptionsGetErrorBody:
        match status_code:
            case 422:
                return decode_json[HttpValidationError](content)
            case _:
                return RawError(status_code, content)


my_subscriptions_v1_recurr_me_subscriptions_get_error_mapper: Final[
    ErrorMapper[MySubscriptionsV1RecurrMeSubscriptionsGetErrorBody]
] = _MySubscriptionsV1RecurrMeSubscriptionsGetError()
