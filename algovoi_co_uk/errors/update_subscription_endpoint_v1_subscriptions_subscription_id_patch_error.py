from __future__ import annotations

from dataclasses import dataclass
from typing import Final, TypeAlias

from ..core import ErrorMapper, RawError, decode_json
from ..models.http_validation_error import HttpValidationError

UpdateSubscriptionEndpointV1SubscriptionsSubscriptionIdPatchErrorBody: TypeAlias = HttpValidationError | RawError


@dataclass(frozen=True, slots=True)
class _UpdateSubscriptionEndpointV1SubscriptionsSubscriptionIdPatchError:
    def map(
        self, status_code: int, content: bytes
    ) -> UpdateSubscriptionEndpointV1SubscriptionsSubscriptionIdPatchErrorBody:
        match status_code:
            case 422:
                return decode_json[HttpValidationError](content)
            case _:
                return RawError(status_code, content)


update_subscription_endpoint_v1_subscriptions_subscription_id_patch_error_mapper: Final[
    ErrorMapper[UpdateSubscriptionEndpointV1SubscriptionsSubscriptionIdPatchErrorBody]
] = _UpdateSubscriptionEndpointV1SubscriptionsSubscriptionIdPatchError()
