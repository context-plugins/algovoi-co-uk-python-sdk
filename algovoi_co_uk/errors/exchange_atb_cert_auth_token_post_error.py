from __future__ import annotations

from dataclasses import dataclass
from typing import Final, TypeAlias

from ..core import ErrorMapper, RawError, decode_json
from ..models.http_validation_error import HttpValidationError

ExchangeAtbCertAuthTokenPostErrorBody: TypeAlias = HttpValidationError | RawError


@dataclass(frozen=True, slots=True)
class _ExchangeAtbCertAuthTokenPostError:
    def map(self, status_code: int, content: bytes) -> ExchangeAtbCertAuthTokenPostErrorBody:
        match status_code:
            case 422:
                return decode_json[HttpValidationError](content)
            case _:
                return RawError(status_code, content)


exchange_atb_cert_auth_token_post_error_mapper: Final[
    ErrorMapper[ExchangeAtbCertAuthTokenPostErrorBody]
] = _ExchangeAtbCertAuthTokenPostError()
