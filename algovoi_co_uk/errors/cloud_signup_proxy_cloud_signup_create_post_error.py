from __future__ import annotations

from dataclasses import dataclass
from typing import Final, TypeAlias

from ..core import ErrorMapper, RawError, decode_json
from ..models.http_validation_error import HttpValidationError

CloudSignupProxyCloudSignupCreatePostErrorBody: TypeAlias = HttpValidationError | RawError


@dataclass(frozen=True, slots=True)
class _CloudSignupProxyCloudSignupCreatePostError:
    def map(self, status_code: int, content: bytes) -> CloudSignupProxyCloudSignupCreatePostErrorBody:
        match status_code:
            case 422:
                return decode_json[HttpValidationError](content)
            case _:
                return RawError(status_code, content)


cloud_signup_proxy_cloud_signup_create_post_error_mapper: Final[
    ErrorMapper[CloudSignupProxyCloudSignupCreatePostErrorBody]
] = _CloudSignupProxyCloudSignupCreatePostError()
