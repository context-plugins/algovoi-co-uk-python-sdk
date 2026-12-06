from __future__ import annotations

from dataclasses import dataclass
from typing import Final, TypeAlias

from ..core import ErrorMapper, RawError, decode_json
from ..models.http_validation_error import HttpValidationError

GetMandatePortalMandatePortalMandateIdGetErrorBody: TypeAlias = HttpValidationError | RawError


@dataclass(frozen=True, slots=True)
class _GetMandatePortalMandatePortalMandateIdGetError:
    def map(self, status_code: int, content: bytes) -> GetMandatePortalMandatePortalMandateIdGetErrorBody:
        match status_code:
            case 422:
                return decode_json[HttpValidationError](content)
            case _:
                return RawError(status_code, content)


get_mandate_portal_mandate_portal_mandate_id_get_error_mapper: Final[
    ErrorMapper[GetMandatePortalMandatePortalMandateIdGetErrorBody]
] = _GetMandatePortalMandatePortalMandateIdGetError()
