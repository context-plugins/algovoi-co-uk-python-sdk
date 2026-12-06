from __future__ import annotations

from dataclasses import dataclass
from typing import Final, TypeAlias

from ..core import ErrorMapper, RawError, decode_json
from ..models.http_validation_error import HttpValidationError

MppResourceMppResourceIdGetErrorBody: TypeAlias = HttpValidationError | RawError


@dataclass(frozen=True, slots=True)
class _MppResourceMppResourceIdGetError:
    def map(self, status_code: int, content: bytes) -> MppResourceMppResourceIdGetErrorBody:
        match status_code:
            case 402:
                return RawError(status_code, content)
            case 422:
                return decode_json[HttpValidationError](content)
            case _:
                return RawError(status_code, content)


mpp_resource_mpp_resource_id_get_error_mapper: Final[
    ErrorMapper[MppResourceMppResourceIdGetErrorBody]
] = _MppResourceMppResourceIdGetError()
