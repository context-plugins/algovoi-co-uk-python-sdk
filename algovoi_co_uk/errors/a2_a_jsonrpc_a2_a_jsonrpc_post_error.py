from __future__ import annotations

from dataclasses import dataclass
from typing import Final, TypeAlias

from ..core import ErrorMapper, RawError, decode_json
from ..models.http_validation_error import HttpValidationError

A2AJsonrpcA2AJsonrpcPostErrorBody: TypeAlias = HttpValidationError | RawError


@dataclass(frozen=True, slots=True)
class _A2AJsonrpcA2AJsonrpcPostError:
    def map(self, status_code: int, content: bytes) -> A2AJsonrpcA2AJsonrpcPostErrorBody:
        match status_code:
            case 422:
                return decode_json[HttpValidationError](content)
            case _:
                return RawError(status_code, content)


a2_a_jsonrpc_a2_a_jsonrpc_post_error_mapper: Final[
    ErrorMapper[A2AJsonrpcA2AJsonrpcPostErrorBody]
] = _A2AJsonrpcA2AJsonrpcPostError()
