from __future__ import annotations

from dataclasses import dataclass
from typing import Final, TypeAlias

from ..core import ErrorMapper, RawError, decode_json
from ..models.http_validation_error import HttpValidationError

ProvisionSuiteStoreMeshFedProvisionPostErrorBody: TypeAlias = HttpValidationError | RawError


@dataclass(frozen=True, slots=True)
class _ProvisionSuiteStoreMeshFedProvisionPostError:
    def map(self, status_code: int, content: bytes) -> ProvisionSuiteStoreMeshFedProvisionPostErrorBody:
        match status_code:
            case 422:
                return decode_json[HttpValidationError](content)
            case _:
                return RawError(status_code, content)


provision_suite_store_mesh_fed_provision_post_error_mapper: Final[
    ErrorMapper[ProvisionSuiteStoreMeshFedProvisionPostErrorBody]
] = _ProvisionSuiteStoreMeshFedProvisionPostError()
