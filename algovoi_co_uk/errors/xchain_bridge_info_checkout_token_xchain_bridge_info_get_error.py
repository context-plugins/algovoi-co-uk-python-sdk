from __future__ import annotations

from dataclasses import dataclass
from typing import Final, TypeAlias

from ..core import ErrorMapper, RawError, decode_json
from ..models.http_validation_error import HttpValidationError

XchainBridgeInfoCheckoutTokenXchainBridgeInfoGetErrorBody: TypeAlias = HttpValidationError | RawError


@dataclass(frozen=True, slots=True)
class _XchainBridgeInfoCheckoutTokenXchainBridgeInfoGetError:
    def map(self, status_code: int, content: bytes) -> XchainBridgeInfoCheckoutTokenXchainBridgeInfoGetErrorBody:
        match status_code:
            case 422:
                return decode_json[HttpValidationError](content)
            case _:
                return RawError(status_code, content)


xchain_bridge_info_checkout_token_xchain_bridge_info_get_error_mapper: Final[
    ErrorMapper[XchainBridgeInfoCheckoutTokenXchainBridgeInfoGetErrorBody]
] = _XchainBridgeInfoCheckoutTokenXchainBridgeInfoGetError()
