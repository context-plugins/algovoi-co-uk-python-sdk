from __future__ import annotations

from dataclasses import dataclass
from typing import Final, TypeAlias

from ..core import ErrorMapper, RawError, decode_json
from ..models.http_validation_error import HttpValidationError

ChallengeEndpointV1RecurrAuthChallengePostErrorBody: TypeAlias = HttpValidationError | RawError


@dataclass(frozen=True, slots=True)
class _ChallengeEndpointV1RecurrAuthChallengePostError:
    def map(self, status_code: int, content: bytes) -> ChallengeEndpointV1RecurrAuthChallengePostErrorBody:
        match status_code:
            case 422:
                return decode_json[HttpValidationError](content)
            case _:
                return RawError(status_code, content)


challenge_endpoint_v1_recurr_auth_challenge_post_error_mapper: Final[
    ErrorMapper[ChallengeEndpointV1RecurrAuthChallengePostErrorBody]
] = _ChallengeEndpointV1RecurrAuthChallengePostError()
