from __future__ import annotations

from dataclasses import dataclass
from typing import Final, TypeAlias

from ..core import ErrorMapper, RawError, decode_json
from ..models.http_validation_error import HttpValidationError

AbandonCheckoutCheckoutTokenAbandonPostErrorBody: TypeAlias = HttpValidationError | RawError


@dataclass(frozen=True, slots=True)
class _AbandonCheckoutCheckoutTokenAbandonPostError:
    def map(self, status_code: int, content: bytes) -> AbandonCheckoutCheckoutTokenAbandonPostErrorBody:
        match status_code:
            case 422:
                return decode_json[HttpValidationError](content)
            case _:
                return RawError(status_code, content)


abandon_checkout_checkout_token_abandon_post_error_mapper: Final[
    ErrorMapper[AbandonCheckoutCheckoutTokenAbandonPostErrorBody]
] = _AbandonCheckoutCheckoutTokenAbandonPostError()
