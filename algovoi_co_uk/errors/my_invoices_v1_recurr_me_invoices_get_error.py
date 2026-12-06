from __future__ import annotations

from dataclasses import dataclass
from typing import Final, TypeAlias

from ..core import ErrorMapper, RawError, decode_json
from ..models.http_validation_error import HttpValidationError

MyInvoicesV1RecurrMeInvoicesGetErrorBody: TypeAlias = HttpValidationError | RawError


@dataclass(frozen=True, slots=True)
class _MyInvoicesV1RecurrMeInvoicesGetError:
    def map(self, status_code: int, content: bytes) -> MyInvoicesV1RecurrMeInvoicesGetErrorBody:
        match status_code:
            case 422:
                return decode_json[HttpValidationError](content)
            case _:
                return RawError(status_code, content)


my_invoices_v1_recurr_me_invoices_get_error_mapper: Final[
    ErrorMapper[MyInvoicesV1RecurrMeInvoicesGetErrorBody]
] = _MyInvoicesV1RecurrMeInvoicesGetError()
