from __future__ import annotations

from dataclasses import dataclass
from typing import Final, TypeAlias

from ..core import ErrorMapper, RawError, decode_json
from ..models.http_validation_error import HttpValidationError

ResumeSubscriptionEndpointV1SubscriptionsSubscriptionIdResumePostErrorBody: TypeAlias = HttpValidationError | RawError


@dataclass(frozen=True, slots=True)
class _ResumeSubscriptionEndpointV1SubscriptionsSubscriptionIdResumePostError:
    def map(
        self, status_code: int, content: bytes
    ) -> ResumeSubscriptionEndpointV1SubscriptionsSubscriptionIdResumePostErrorBody:
        match status_code:
            case 422:
                return decode_json[HttpValidationError](content)
            case _:
                return RawError(status_code, content)


resume_subscription_endpoint_v1_subscriptions_subscription_id_resume_post_error_mapper: Final[
    ErrorMapper[ResumeSubscriptionEndpointV1SubscriptionsSubscriptionIdResumePostErrorBody]
] = _ResumeSubscriptionEndpointV1SubscriptionsSubscriptionIdResumePostError()
