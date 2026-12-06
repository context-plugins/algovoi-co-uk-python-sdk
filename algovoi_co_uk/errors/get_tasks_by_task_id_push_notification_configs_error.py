from __future__ import annotations

from dataclasses import dataclass
from typing import Final, TypeAlias

from ..core import ErrorMapper, RawError, decode_json
from ..models.http_validation_error import HttpValidationError

GetTasksByTaskIdPushNotificationConfigsErrorBody: TypeAlias = HttpValidationError | RawError


@dataclass(frozen=True, slots=True)
class _GetTasksByTaskIdPushNotificationConfigsError:
    def map(self, status_code: int, content: bytes) -> GetTasksByTaskIdPushNotificationConfigsErrorBody:
        match status_code:
            case 422:
                return decode_json[HttpValidationError](content)
            case _:
                return RawError(status_code, content)


get_tasks_by_task_id_push_notification_configs_error_mapper: Final[
    ErrorMapper[GetTasksByTaskIdPushNotificationConfigsErrorBody]
] = _GetTasksByTaskIdPushNotificationConfigsError()
