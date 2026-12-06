from __future__ import annotations

from dataclasses import dataclass
from typing import Final, TypeAlias

from ..core import ErrorMapper, RawError, decode_json
from ..models.error_get_profile402 import ErrorGetProfile402

GetProfileErrorBody: TypeAlias = ErrorGetProfile402 | RawError


@dataclass(frozen=True, slots=True)
class _GetProfileError:
    def map(self, status_code: int, content: bytes) -> GetProfileErrorBody:
        match status_code:
            case 402:
                return decode_json[ErrorGetProfile402](content)
            case 404:
                return RawError(status_code, content)
            case _:
                return RawError(status_code, content)


get_profile_error_mapper: Final[ErrorMapper[GetProfileErrorBody]] = _GetProfileError()
