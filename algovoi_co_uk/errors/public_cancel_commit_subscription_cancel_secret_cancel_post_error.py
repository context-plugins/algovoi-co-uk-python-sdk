from __future__ import annotations

from dataclasses import dataclass
from typing import Final, TypeAlias

from ..core import ErrorMapper, RawError, decode_json
from ..models.http_validation_error import HttpValidationError

PublicCancelCommitSubscriptionCancelSecretCancelPostErrorBody: TypeAlias = HttpValidationError | RawError


@dataclass(frozen=True, slots=True)
class _PublicCancelCommitSubscriptionCancelSecretCancelPostError:
    def map(self, status_code: int, content: bytes) -> PublicCancelCommitSubscriptionCancelSecretCancelPostErrorBody:
        match status_code:
            case 422:
                return decode_json[HttpValidationError](content)
            case _:
                return RawError(status_code, content)


public_cancel_commit_subscription_cancel_secret_cancel_post_error_mapper: Final[
    ErrorMapper[PublicCancelCommitSubscriptionCancelSecretCancelPostErrorBody]
] = _PublicCancelCommitSubscriptionCancelSecretCancelPostError()
