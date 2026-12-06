from __future__ import annotations

from dataclasses import dataclass
from typing import Final, TypeAlias

from ..core import ErrorMapper, RawError, decode_json
from ..models.http_validation_error import HttpValidationError

PushNotificationConfigTasksTaskIdPushNotificationConfigsConfigIdGetErrorBody: TypeAlias = HttpValidationError | RawError


@dataclass(frozen=True, slots=True)
class _PushNotificationConfigTasksTaskIdPushNotificationConfigsConfigIdGetError:
    def map(
        self, status_code: int, content: bytes
    ) -> PushNotificationConfigTasksTaskIdPushNotificationConfigsConfigIdGetErrorBody:
        match status_code:
            case 422:
                return decode_json[HttpValidationError](content)
            case _:
                return RawError(status_code, content)


push_notification_config_tasks_task_id_push_notification_configs_config_id_get_error_mapper: Final[
    ErrorMapper[PushNotificationConfigTasksTaskIdPushNotificationConfigsConfigIdGetErrorBody]
] = _PushNotificationConfigTasksTaskIdPushNotificationConfigsConfigIdGetError()
