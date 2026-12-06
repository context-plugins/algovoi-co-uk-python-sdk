from __future__ import annotations

from dataclasses import dataclass
from typing import Final, TypeAlias

from ..core import ErrorMapper, RawError, decode_json
from ..models.http_validation_error import HttpValidationError

PortalTopupCaptureMandatePortalMandateIdTopupCapturePostErrorBody: TypeAlias = HttpValidationError | RawError


@dataclass(frozen=True, slots=True)
class _PortalTopupCaptureMandatePortalMandateIdTopupCapturePostError:
    def map(
        self, status_code: int, content: bytes
    ) -> PortalTopupCaptureMandatePortalMandateIdTopupCapturePostErrorBody:
        match status_code:
            case 422:
                return decode_json[HttpValidationError](content)
            case _:
                return RawError(status_code, content)


portal_topup_capture_mandate_portal_mandate_id_topup_capture_post_error_mapper: Final[
    ErrorMapper[PortalTopupCaptureMandatePortalMandateIdTopupCapturePostErrorBody]
] = _PortalTopupCaptureMandatePortalMandateIdTopupCapturePostError()
