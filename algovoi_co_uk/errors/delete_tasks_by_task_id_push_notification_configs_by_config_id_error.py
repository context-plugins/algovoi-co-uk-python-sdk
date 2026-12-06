from __future__ import annotations

from dataclasses import dataclass
from typing import Final, TypeAlias

from ..core import ErrorMapper, RawError, decode_json
from ..models.http_validation_error import HttpValidationError

DeleteTasksByTaskIdPushNotificationConfigsByConfigIdErrorBody: TypeAlias = HttpValidationError | RawError


@dataclass(frozen=True, slots=True)
class _DeleteTasksByTaskIdPushNotificationConfigsByConfigIdError:
    def map(self, status_code: int, content: bytes) -> DeleteTasksByTaskIdPushNotificationConfigsByConfigIdErrorBody:
        match status_code:
            case 422:
                return decode_json[HttpValidationError](content)
            case _:
                return RawError(status_code, content)


delete_tasks_by_task_id_push_notification_configs_by_config_id_error_mapper: Final[
    ErrorMapper[DeleteTasksByTaskIdPushNotificationConfigsByConfigIdErrorBody]
] = _DeleteTasksByTaskIdPushNotificationConfigsByConfigIdError()
