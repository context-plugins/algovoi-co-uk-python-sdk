from __future__ import annotations

from dataclasses import dataclass
from typing import Final, TypeAlias

from ..core import ErrorMapper, RawError, decode_json
from ..models.http_validation_error import HttpValidationError

SuiteStoreSettledSuiteStoreSettledPostErrorBody: TypeAlias = HttpValidationError | RawError


@dataclass(frozen=True, slots=True)
class _SuiteStoreSettledSuiteStoreSettledPostError:
    def map(self, status_code: int, content: bytes) -> SuiteStoreSettledSuiteStoreSettledPostErrorBody:
        match status_code:
            case 422:
                return decode_json[HttpValidationError](content)
            case _:
                return RawError(status_code, content)


suite_store_settled_suite_store_settled_post_error_mapper: Final[
    ErrorMapper[SuiteStoreSettledSuiteStoreSettledPostErrorBody]
] = _SuiteStoreSettledSuiteStoreSettledPostError()
