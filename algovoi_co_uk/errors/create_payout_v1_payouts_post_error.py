from __future__ import annotations

from dataclasses import dataclass
from typing import Final, TypeAlias

from ..core import ErrorMapper, RawError, decode_json
from ..models.http_validation_error import HttpValidationError

CreatePayoutV1PayoutsPostErrorBody: TypeAlias = HttpValidationError | RawError


@dataclass(frozen=True, slots=True)
class _CreatePayoutV1PayoutsPostError:
    def map(self, status_code: int, content: bytes) -> CreatePayoutV1PayoutsPostErrorBody:
        match status_code:
            case 422:
                return decode_json[HttpValidationError](content)
            case _:
                return RawError(status_code, content)


create_payout_v1_payouts_post_error_mapper: Final[
    ErrorMapper[CreatePayoutV1PayoutsPostErrorBody]
] = _CreatePayoutV1PayoutsPostError()
