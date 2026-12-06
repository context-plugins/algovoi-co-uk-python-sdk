from __future__ import annotations

from dataclasses import dataclass
from typing import Final, TypeAlias

from ..core import ErrorMapper, RawError, decode_json
from ..models.http_validation_error import HttpValidationError

GetTaskTasksTaskIdGetErrorBody: TypeAlias = HttpValidationError | RawError


@dataclass(frozen=True, slots=True)
class _GetTaskTasksTaskIdGetError:
    def map(self, status_code: int, content: bytes) -> GetTaskTasksTaskIdGetErrorBody:
        match status_code:
            case 422:
                return decode_json[HttpValidationError](content)
            case _:
                return RawError(status_code, content)


get_task_tasks_task_id_get_error_mapper: Final[
    ErrorMapper[GetTaskTasksTaskIdGetErrorBody]
] = _GetTaskTasksTaskIdGetError()
