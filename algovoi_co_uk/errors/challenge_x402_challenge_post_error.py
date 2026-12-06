from __future__ import annotations

from dataclasses import dataclass
from typing import Final, TypeAlias

from ..core import ErrorMapper, RawError, decode_json
from ..models.http_validation_error import HttpValidationError

ChallengeX402ChallengePostErrorBody: TypeAlias = HttpValidationError | RawError


@dataclass(frozen=True, slots=True)
class _ChallengeX402ChallengePostError:
    def map(self, status_code: int, content: bytes) -> ChallengeX402ChallengePostErrorBody:
        match status_code:
            case 422:
                return decode_json[HttpValidationError](content)
            case _:
                return RawError(status_code, content)


challenge_x402_challenge_post_error_mapper: Final[
    ErrorMapper[ChallengeX402ChallengePostErrorBody]
] = _ChallengeX402ChallengePostError()
