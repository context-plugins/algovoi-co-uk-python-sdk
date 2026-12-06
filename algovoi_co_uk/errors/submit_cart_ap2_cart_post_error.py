from __future__ import annotations

from dataclasses import dataclass
from typing import Final, TypeAlias

from ..core import ErrorMapper, RawError, decode_json
from ..models.http_validation_error import HttpValidationError

SubmitCartAp2CartPostErrorBody: TypeAlias = HttpValidationError | RawError


@dataclass(frozen=True, slots=True)
class _SubmitCartAp2CartPostError:
    def map(self, status_code: int, content: bytes) -> SubmitCartAp2CartPostErrorBody:
        match status_code:
            case 422:
                return decode_json[HttpValidationError](content)
            case _:
                return RawError(status_code, content)


submit_cart_ap2_cart_post_error_mapper: Final[
    ErrorMapper[SubmitCartAp2CartPostErrorBody]
] = _SubmitCartAp2CartPostError()
