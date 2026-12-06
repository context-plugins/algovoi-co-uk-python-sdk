from __future__ import annotations

from dataclasses import dataclass
from typing import Final, TypeAlias

from ..core import ErrorMapper, RawError, decode_json
from ..models.http_validation_error import HttpValidationError

TrustQueryComplianceTrustQueryPostErrorBody: TypeAlias = HttpValidationError | RawError


@dataclass(frozen=True, slots=True)
class _TrustQueryComplianceTrustQueryPostError:
    def map(self, status_code: int, content: bytes) -> TrustQueryComplianceTrustQueryPostErrorBody:
        match status_code:
            case 422:
                return decode_json[HttpValidationError](content)
            case _:
                return RawError(status_code, content)


trust_query_compliance_trust_query_post_error_mapper: Final[
    ErrorMapper[TrustQueryComplianceTrustQueryPostErrorBody]
] = _TrustQueryComplianceTrustQueryPostError()
