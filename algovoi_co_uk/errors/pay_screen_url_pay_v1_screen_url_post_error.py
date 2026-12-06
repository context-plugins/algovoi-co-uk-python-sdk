from __future__ import annotations

from dataclasses import dataclass
from typing import Any, Final, TypeAlias

from ..core import ErrorMapper, RawError, decode_json
from ..models.http_validation_error import HttpValidationError

PayScreenUrlPayV1ScreenUrlPostErrorBody: TypeAlias = dict[str, Any] | HttpValidationError | RawError


@dataclass(frozen=True, slots=True)
class _PayScreenUrlPayV1ScreenUrlPostError:
    def map(self, status_code: int, content: bytes) -> PayScreenUrlPayV1ScreenUrlPostErrorBody:
        match status_code:
            case 402:
                return decode_json[dict[str, Any]](content)
            case 422:
                return decode_json[HttpValidationError](content)
            case _:
                return RawError(status_code, content)


pay_screen_url_pay_v1_screen_url_post_error_mapper: Final[
    ErrorMapper[PayScreenUrlPayV1ScreenUrlPostErrorBody]
] = _PayScreenUrlPayV1ScreenUrlPostError()
