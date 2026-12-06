from __future__ import annotations

from dataclasses import dataclass
from typing import Final, TypeAlias

from ..core import ErrorMapper, RawError, decode_json
from ..models.http_validation_error import HttpValidationError

ExtendedAgentCardExtendedAgentCardGetErrorBody: TypeAlias = HttpValidationError | RawError


@dataclass(frozen=True, slots=True)
class _ExtendedAgentCardExtendedAgentCardGetError:
    def map(self, status_code: int, content: bytes) -> ExtendedAgentCardExtendedAgentCardGetErrorBody:
        match status_code:
            case 422:
                return decode_json[HttpValidationError](content)
            case _:
                return RawError(status_code, content)


extended_agent_card_extended_agent_card_get_error_mapper: Final[
    ErrorMapper[ExtendedAgentCardExtendedAgentCardGetErrorBody]
] = _ExtendedAgentCardExtendedAgentCardGetError()
