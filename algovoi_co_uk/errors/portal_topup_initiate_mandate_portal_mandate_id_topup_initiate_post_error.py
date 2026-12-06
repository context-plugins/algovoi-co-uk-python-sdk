from __future__ import annotations

from dataclasses import dataclass
from typing import Final, TypeAlias

from ..core import ErrorMapper, RawError, decode_json
from ..models.http_validation_error import HttpValidationError

PortalTopupInitiateMandatePortalMandateIdTopupInitiatePostErrorBody: TypeAlias = HttpValidationError | RawError


@dataclass(frozen=True, slots=True)
class _PortalTopupInitiateMandatePortalMandateIdTopupInitiatePostError:
    def map(
        self, status_code: int, content: bytes
    ) -> PortalTopupInitiateMandatePortalMandateIdTopupInitiatePostErrorBody:
        match status_code:
            case 422:
                return decode_json[HttpValidationError](content)
            case _:
                return RawError(status_code, content)


portal_topup_initiate_mandate_portal_mandate_id_topup_initiate_post_error_mapper: Final[
    ErrorMapper[PortalTopupInitiateMandatePortalMandateIdTopupInitiatePostErrorBody]
] = _PortalTopupInitiateMandatePortalMandateIdTopupInitiatePostError()
