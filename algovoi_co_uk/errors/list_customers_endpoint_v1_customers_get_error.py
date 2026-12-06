from __future__ import annotations

from dataclasses import dataclass
from typing import Final, TypeAlias

from ..core import ErrorMapper, RawError, decode_json
from ..models.http_validation_error import HttpValidationError

ListCustomersEndpointV1CustomersGetErrorBody: TypeAlias = HttpValidationError | RawError


@dataclass(frozen=True, slots=True)
class _ListCustomersEndpointV1CustomersGetError:
    def map(self, status_code: int, content: bytes) -> ListCustomersEndpointV1CustomersGetErrorBody:
        match status_code:
            case 422:
                return decode_json[HttpValidationError](content)
            case _:
                return RawError(status_code, content)


list_customers_endpoint_v1_customers_get_error_mapper: Final[
    ErrorMapper[ListCustomersEndpointV1CustomersGetErrorBody]
] = _ListCustomersEndpointV1CustomersGetError()
