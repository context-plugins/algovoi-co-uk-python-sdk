from __future__ import annotations

from dataclasses import dataclass
from typing import Final, TypeAlias

from ..core import ErrorMapper, RawError, decode_json
from ..models.http_validation_error import HttpValidationError

SuiteStoreActivateSuiteStoreOrderTokenActivatePostErrorBody: TypeAlias = HttpValidationError | RawError


@dataclass(frozen=True, slots=True)
class _SuiteStoreActivateSuiteStoreOrderTokenActivatePostError:
    def map(self, status_code: int, content: bytes) -> SuiteStoreActivateSuiteStoreOrderTokenActivatePostErrorBody:
        match status_code:
            case 422:
                return decode_json[HttpValidationError](content)
            case _:
                return RawError(status_code, content)


suite_store_activate_suite_store_order_token_activate_post_error_mapper: Final[
    ErrorMapper[SuiteStoreActivateSuiteStoreOrderTokenActivatePostErrorBody]
] = _SuiteStoreActivateSuiteStoreOrderTokenActivatePostError()
