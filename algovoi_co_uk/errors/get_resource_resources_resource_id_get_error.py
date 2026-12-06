from __future__ import annotations

from dataclasses import dataclass
from typing import Final, TypeAlias

from ..core import ErrorMapper, RawError, decode_json
from ..models.http_validation_error import HttpValidationError

GetResourceResourcesResourceIdGetErrorBody: TypeAlias = HttpValidationError | RawError


@dataclass(frozen=True, slots=True)
class _GetResourceResourcesResourceIdGetError:
    def map(self, status_code: int, content: bytes) -> GetResourceResourcesResourceIdGetErrorBody:
        match status_code:
            case 422:
                return decode_json[HttpValidationError](content)
            case _:
                return RawError(status_code, content)


get_resource_resources_resource_id_get_error_mapper: Final[
    ErrorMapper[GetResourceResourcesResourceIdGetErrorBody]
] = _GetResourceResourcesResourceIdGetError()
