from __future__ import annotations

from dataclasses import dataclass
from typing import Final, TypeAlias

from ..core import ErrorMapper, RawError, decode_json
from ..models.http_validation_error import HttpValidationError

ManualPullEndpointV1RecurringPullsPostErrorBody: TypeAlias = HttpValidationError | RawError


@dataclass(frozen=True, slots=True)
class _ManualPullEndpointV1RecurringPullsPostError:
    def map(self, status_code: int, content: bytes) -> ManualPullEndpointV1RecurringPullsPostErrorBody:
        match status_code:
            case 422:
                return decode_json[HttpValidationError](content)
            case _:
                return RawError(status_code, content)


manual_pull_endpoint_v1_recurring_pulls_post_error_mapper: Final[
    ErrorMapper[ManualPullEndpointV1RecurringPullsPostErrorBody]
] = _ManualPullEndpointV1RecurringPullsPostError()
