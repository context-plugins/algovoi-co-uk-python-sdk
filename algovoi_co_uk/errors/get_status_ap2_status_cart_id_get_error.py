from __future__ import annotations

from dataclasses import dataclass
from typing import Final, TypeAlias

from ..core import ErrorMapper, RawError, decode_json
from ..models.http_validation_error import HttpValidationError

GetStatusAp2StatusCartIdGetErrorBody: TypeAlias = HttpValidationError | RawError


@dataclass(frozen=True, slots=True)
class _GetStatusAp2StatusCartIdGetError:
    def map(self, status_code: int, content: bytes) -> GetStatusAp2StatusCartIdGetErrorBody:
        match status_code:
            case 422:
                return decode_json[HttpValidationError](content)
            case _:
                return RawError(status_code, content)


get_status_ap2_status_cart_id_get_error_mapper: Final[
    ErrorMapper[GetStatusAp2StatusCartIdGetErrorBody]
] = _GetStatusAp2StatusCartIdGetError()
