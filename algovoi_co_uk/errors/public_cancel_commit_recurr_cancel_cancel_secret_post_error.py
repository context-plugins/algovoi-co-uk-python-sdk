from __future__ import annotations

from dataclasses import dataclass
from typing import Final, TypeAlias

from ..core import ErrorMapper, RawError, decode_json
from ..models.http_validation_error import HttpValidationError

PublicCancelCommitRecurrCancelCancelSecretPostErrorBody: TypeAlias = HttpValidationError | RawError


@dataclass(frozen=True, slots=True)
class _PublicCancelCommitRecurrCancelCancelSecretPostError:
    def map(self, status_code: int, content: bytes) -> PublicCancelCommitRecurrCancelCancelSecretPostErrorBody:
        match status_code:
            case 422:
                return decode_json[HttpValidationError](content)
            case _:
                return RawError(status_code, content)


public_cancel_commit_recurr_cancel_cancel_secret_post_error_mapper: Final[
    ErrorMapper[PublicCancelCommitRecurrCancelCancelSecretPostErrorBody]
] = _PublicCancelCommitRecurrCancelCancelSecretPostError()
