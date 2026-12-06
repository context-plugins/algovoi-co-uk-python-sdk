from __future__ import annotations

from dataclasses import dataclass
from typing import Final, TypeAlias

from ..core import ErrorMapper, RawError

PutMppProbeErrorBody: TypeAlias = RawError


@dataclass(frozen=True, slots=True)
class _PutMppProbeError:
    def map(self, status_code: int, content: bytes) -> PutMppProbeErrorBody:
        match status_code:
            case 402:
                return RawError(status_code, content)
            case _:
                return RawError(status_code, content)


put_mpp_probe_error_mapper: Final[ErrorMapper[PutMppProbeErrorBody]] = _PutMppProbeError()
