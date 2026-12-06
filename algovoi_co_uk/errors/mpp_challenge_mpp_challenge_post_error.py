from __future__ import annotations

from dataclasses import dataclass
from typing import Final, TypeAlias

from ..core import ErrorMapper, RawError, decode_json
from ..models.http_validation_error import HttpValidationError

MppChallengeMppChallengePostErrorBody: TypeAlias = HttpValidationError | RawError


@dataclass(frozen=True, slots=True)
class _MppChallengeMppChallengePostError:
    def map(self, status_code: int, content: bytes) -> MppChallengeMppChallengePostErrorBody:
        match status_code:
            case 422:
                return decode_json[HttpValidationError](content)
            case _:
                return RawError(status_code, content)


mpp_challenge_mpp_challenge_post_error_mapper: Final[
    ErrorMapper[MppChallengeMppChallengePostErrorBody]
] = _MppChallengeMppChallengePostError()
