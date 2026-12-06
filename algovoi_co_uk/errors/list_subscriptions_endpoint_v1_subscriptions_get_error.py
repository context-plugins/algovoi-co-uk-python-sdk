from __future__ import annotations

from dataclasses import dataclass
from typing import Final, TypeAlias

from ..core import ErrorMapper, RawError, decode_json
from ..models.http_validation_error import HttpValidationError

ListSubscriptionsEndpointV1SubscriptionsGetErrorBody: TypeAlias = HttpValidationError | RawError


@dataclass(frozen=True, slots=True)
class _ListSubscriptionsEndpointV1SubscriptionsGetError:
    def map(self, status_code: int, content: bytes) -> ListSubscriptionsEndpointV1SubscriptionsGetErrorBody:
        match status_code:
            case 422:
                return decode_json[HttpValidationError](content)
            case _:
                return RawError(status_code, content)


list_subscriptions_endpoint_v1_subscriptions_get_error_mapper: Final[
    ErrorMapper[ListSubscriptionsEndpointV1SubscriptionsGetErrorBody]
] = _ListSubscriptionsEndpointV1SubscriptionsGetError()
