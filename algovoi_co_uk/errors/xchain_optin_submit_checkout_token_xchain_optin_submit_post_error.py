from __future__ import annotations

from dataclasses import dataclass
from typing import Final, TypeAlias

from ..core import ErrorMapper, RawError, decode_json
from ..models.http_validation_error import HttpValidationError

XchainOptinSubmitCheckoutTokenXchainOptinSubmitPostErrorBody: TypeAlias = HttpValidationError | RawError


@dataclass(frozen=True, slots=True)
class _XchainOptinSubmitCheckoutTokenXchainOptinSubmitPostError:
    def map(self, status_code: int, content: bytes) -> XchainOptinSubmitCheckoutTokenXchainOptinSubmitPostErrorBody:
        match status_code:
            case 422:
                return decode_json[HttpValidationError](content)
            case _:
                return RawError(status_code, content)


xchain_optin_submit_checkout_token_xchain_optin_submit_post_error_mapper: Final[
    ErrorMapper[XchainOptinSubmitCheckoutTokenXchainOptinSubmitPostErrorBody]
] = _XchainOptinSubmitCheckoutTokenXchainOptinSubmitPostError()
