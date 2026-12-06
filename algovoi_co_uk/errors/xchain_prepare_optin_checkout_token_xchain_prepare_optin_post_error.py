from __future__ import annotations

from dataclasses import dataclass
from typing import Final, TypeAlias

from ..core import ErrorMapper, RawError, decode_json
from ..models.http_validation_error import HttpValidationError

XchainPrepareOptinCheckoutTokenXchainPrepareOptinPostErrorBody: TypeAlias = HttpValidationError | RawError


@dataclass(frozen=True, slots=True)
class _XchainPrepareOptinCheckoutTokenXchainPrepareOptinPostError:
    def map(self, status_code: int, content: bytes) -> XchainPrepareOptinCheckoutTokenXchainPrepareOptinPostErrorBody:
        match status_code:
            case 422:
                return decode_json[HttpValidationError](content)
            case _:
                return RawError(status_code, content)


xchain_prepare_optin_checkout_token_xchain_prepare_optin_post_error_mapper: Final[
    ErrorMapper[XchainPrepareOptinCheckoutTokenXchainPrepareOptinPostErrorBody]
] = _XchainPrepareOptinCheckoutTokenXchainPrepareOptinPostError()
