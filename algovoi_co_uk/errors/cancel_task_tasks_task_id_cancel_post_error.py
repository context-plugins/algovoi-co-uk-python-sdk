from __future__ import annotations

from dataclasses import dataclass
from typing import Final, TypeAlias

from ..core import ErrorMapper, RawError, decode_json
from ..models.http_validation_error import HttpValidationError

CancelTaskTasksTaskIdCancelPostErrorBody: TypeAlias = HttpValidationError | RawError


@dataclass(frozen=True, slots=True)
class _CancelTaskTasksTaskIdCancelPostError:
    def map(self, status_code: int, content: bytes) -> CancelTaskTasksTaskIdCancelPostErrorBody:
        match status_code:
            case 422:
                return decode_json[HttpValidationError](content)
            case _:
                return RawError(status_code, content)


cancel_task_tasks_task_id_cancel_post_error_mapper: Final[
    ErrorMapper[CancelTaskTasksTaskIdCancelPostErrorBody]
] = _CancelTaskTasksTaskIdCancelPostError()
