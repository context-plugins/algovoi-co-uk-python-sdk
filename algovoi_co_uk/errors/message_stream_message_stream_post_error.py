from __future__ import annotations

from dataclasses import dataclass
from typing import Final, TypeAlias

from ..core import ErrorMapper, RawError, decode_json
from ..models.http_validation_error import HttpValidationError

MessageStreamMessageStreamPostErrorBody: TypeAlias = HttpValidationError | RawError


@dataclass(frozen=True, slots=True)
class _MessageStreamMessageStreamPostError:
    def map(self, status_code: int, content: bytes) -> MessageStreamMessageStreamPostErrorBody:
        match status_code:
            case 422:
                return decode_json[HttpValidationError](content)
            case _:
                return RawError(status_code, content)


message_stream_message_stream_post_error_mapper: Final[
    ErrorMapper[MessageStreamMessageStreamPostErrorBody]
] = _MessageStreamMessageStreamPostError()
