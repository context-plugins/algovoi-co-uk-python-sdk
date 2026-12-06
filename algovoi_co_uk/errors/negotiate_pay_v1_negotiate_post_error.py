from __future__ import annotations

from dataclasses import dataclass
from typing import Final, TypeAlias

from ..core import ErrorMapper, RawError, decode_json
from ..models.http_validation_error import HttpValidationError

NegotiatePayV1NegotiatePostErrorBody: TypeAlias = HttpValidationError | RawError


@dataclass(frozen=True, slots=True)
class _NegotiatePayV1NegotiatePostError:
    def map(self, status_code: int, content: bytes) -> NegotiatePayV1NegotiatePostErrorBody:
        match status_code:
            case 422:
                return decode_json[HttpValidationError](content)
            case _:
                return RawError(status_code, content)


negotiate_pay_v1_negotiate_post_error_mapper: Final[
    ErrorMapper[NegotiatePayV1NegotiatePostErrorBody]
] = _NegotiatePayV1NegotiatePostError()
