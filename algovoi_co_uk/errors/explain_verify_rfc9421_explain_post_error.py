from __future__ import annotations

from dataclasses import dataclass
from typing import Final, TypeAlias

from ..core import ErrorMapper, RawError, decode_json
from ..models.http_validation_error import HttpValidationError

ExplainVerifyRfc9421ExplainPostErrorBody: TypeAlias = HttpValidationError | RawError


@dataclass(frozen=True, slots=True)
class _ExplainVerifyRfc9421ExplainPostError:
    def map(self, status_code: int, content: bytes) -> ExplainVerifyRfc9421ExplainPostErrorBody:
        match status_code:
            case 422:
                return decode_json[HttpValidationError](content)
            case _:
                return RawError(status_code, content)


explain_verify_rfc9421_explain_post_error_mapper: Final[
    ErrorMapper[ExplainVerifyRfc9421ExplainPostErrorBody]
] = _ExplainVerifyRfc9421ExplainPostError()
