from __future__ import annotations

from dataclasses import dataclass
from typing import Final, TypeAlias

from ..core import ErrorMapper, RawError, decode_json
from ..models.http_validation_error import HttpValidationError

SessionStatusAuthTokenStatusGetErrorBody: TypeAlias = HttpValidationError | RawError


@dataclass(frozen=True, slots=True)
class _SessionStatusAuthTokenStatusGetError:
    def map(self, status_code: int, content: bytes) -> SessionStatusAuthTokenStatusGetErrorBody:
        match status_code:
            case 422:
                return decode_json[HttpValidationError](content)
            case _:
                return RawError(status_code, content)


session_status_auth_token_status_get_error_mapper: Final[
    ErrorMapper[SessionStatusAuthTokenStatusGetErrorBody]
] = _SessionStatusAuthTokenStatusGetError()
