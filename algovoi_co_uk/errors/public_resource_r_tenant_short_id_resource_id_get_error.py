from __future__ import annotations

from dataclasses import dataclass
from typing import Final, TypeAlias

from ..core import ErrorMapper, RawError, decode_json
from ..models.http_validation_error import HttpValidationError

PublicResourceRTenantShortIdResourceIdGetErrorBody: TypeAlias = HttpValidationError | RawError


@dataclass(frozen=True, slots=True)
class _PublicResourceRTenantShortIdResourceIdGetError:
    def map(self, status_code: int, content: bytes) -> PublicResourceRTenantShortIdResourceIdGetErrorBody:
        match status_code:
            case 402 | 404:
                return RawError(status_code, content)
            case 422:
                return decode_json[HttpValidationError](content)
            case _:
                return RawError(status_code, content)


public_resource_r_tenant_short_id_resource_id_get_error_mapper: Final[
    ErrorMapper[PublicResourceRTenantShortIdResourceIdGetErrorBody]
] = _PublicResourceRTenantShortIdResourceIdGetError()
