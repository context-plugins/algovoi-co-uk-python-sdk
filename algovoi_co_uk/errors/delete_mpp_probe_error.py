from __future__ import annotations

from dataclasses import dataclass
from typing import Final, TypeAlias

from ..core import ErrorMapper, RawError

DeleteMppProbeErrorBody: TypeAlias = RawError


@dataclass(frozen=True, slots=True)
class _DeleteMppProbeError:
    def map(self, status_code: int, content: bytes) -> DeleteMppProbeErrorBody:
        match status_code:
            case 402:
                return RawError(status_code, content)
            case _:
                return RawError(status_code, content)


delete_mpp_probe_error_mapper: Final[ErrorMapper[DeleteMppProbeErrorBody]] = _DeleteMppProbeError()
