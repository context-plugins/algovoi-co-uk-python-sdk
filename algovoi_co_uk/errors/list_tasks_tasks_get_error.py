from __future__ import annotations

from dataclasses import dataclass
from typing import Final, TypeAlias

from ..core import ErrorMapper, RawError, decode_json
from ..models.http_validation_error import HttpValidationError

ListTasksTasksGetErrorBody: TypeAlias = HttpValidationError | RawError


@dataclass(frozen=True, slots=True)
class _ListTasksTasksGetError:
    def map(self, status_code: int, content: bytes) -> ListTasksTasksGetErrorBody:
        match status_code:
            case 422:
                return decode_json[HttpValidationError](content)
            case _:
                return RawError(status_code, content)


list_tasks_tasks_get_error_mapper: Final[ErrorMapper[ListTasksTasksGetErrorBody]] = _ListTasksTasksGetError()
