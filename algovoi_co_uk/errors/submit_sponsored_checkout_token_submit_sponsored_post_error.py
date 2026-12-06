from __future__ import annotations

from dataclasses import dataclass
from typing import Final, TypeAlias

from ..core import ErrorMapper, RawError, decode_json
from ..models.http_validation_error import HttpValidationError

SubmitSponsoredCheckoutTokenSubmitSponsoredPostErrorBody: TypeAlias = HttpValidationError | RawError


@dataclass(frozen=True, slots=True)
class _SubmitSponsoredCheckoutTokenSubmitSponsoredPostError:
    def map(self, status_code: int, content: bytes) -> SubmitSponsoredCheckoutTokenSubmitSponsoredPostErrorBody:
        match status_code:
            case 422:
                return decode_json[HttpValidationError](content)
            case _:
                return RawError(status_code, content)


submit_sponsored_checkout_token_submit_sponsored_post_error_mapper: Final[
    ErrorMapper[SubmitSponsoredCheckoutTokenSubmitSponsoredPostErrorBody]
] = _SubmitSponsoredCheckoutTokenSubmitSponsoredPostError()
