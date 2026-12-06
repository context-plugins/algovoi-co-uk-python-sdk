from __future__ import annotations

from dataclasses import dataclass
from typing import Final, TypeAlias

from ..core import ErrorMapper, RawError, decode_json
from ..models.http_validation_error import HttpValidationError

SubmitIntentAp2IntentPostErrorBody: TypeAlias = HttpValidationError | RawError


@dataclass(frozen=True, slots=True)
class _SubmitIntentAp2IntentPostError:
    def map(self, status_code: int, content: bytes) -> SubmitIntentAp2IntentPostErrorBody:
        match status_code:
            case 422:
                return decode_json[HttpValidationError](content)
            case _:
                return RawError(status_code, content)


submit_intent_ap2_intent_post_error_mapper: Final[
    ErrorMapper[SubmitIntentAp2IntentPostErrorBody]
] = _SubmitIntentAp2IntentPostError()
