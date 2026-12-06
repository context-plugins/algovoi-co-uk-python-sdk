from __future__ import annotations

from dataclasses import dataclass
from typing import Final, TypeAlias

from ..core import ErrorMapper, RawError, decode_json
from ..models.http_validation_error import HttpValidationError

ConfirmTokenV1RecurringAuthTokenConfirmPostErrorBody: TypeAlias = HttpValidationError | RawError


@dataclass(frozen=True, slots=True)
class _ConfirmTokenV1RecurringAuthTokenConfirmPostError:
    def map(self, status_code: int, content: bytes) -> ConfirmTokenV1RecurringAuthTokenConfirmPostErrorBody:
        match status_code:
            case 422:
                return decode_json[HttpValidationError](content)
            case _:
                return RawError(status_code, content)


confirm_token_v1_recurring_auth_token_confirm_post_error_mapper: Final[
    ErrorMapper[ConfirmTokenV1RecurringAuthTokenConfirmPostErrorBody]
] = _ConfirmTokenV1RecurringAuthTokenConfirmPostError()
