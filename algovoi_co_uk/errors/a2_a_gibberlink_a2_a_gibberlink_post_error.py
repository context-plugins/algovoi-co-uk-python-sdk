from __future__ import annotations

from dataclasses import dataclass
from typing import Final, TypeAlias

from ..core import ErrorMapper, RawError, decode_json
from ..models.http_validation_error import HttpValidationError

A2AGibberlinkA2AGibberlinkPostErrorBody: TypeAlias = HttpValidationError | RawError


@dataclass(frozen=True, slots=True)
class _A2AGibberlinkA2AGibberlinkPostError:
    def map(self, status_code: int, content: bytes) -> A2AGibberlinkA2AGibberlinkPostErrorBody:
        match status_code:
            case 422:
                return decode_json[HttpValidationError](content)
            case _:
                return RawError(status_code, content)


a2_a_gibberlink_a2_a_gibberlink_post_error_mapper: Final[
    ErrorMapper[A2AGibberlinkA2AGibberlinkPostErrorBody]
] = _A2AGibberlinkA2AGibberlinkPostError()
