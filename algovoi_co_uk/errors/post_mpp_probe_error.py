from __future__ import annotations

from dataclasses import dataclass
from typing import Final, TypeAlias

from ..core import ErrorMapper, RawError

PostMppProbeErrorBody: TypeAlias = RawError


@dataclass(frozen=True, slots=True)
class _PostMppProbeError:
    def map(self, status_code: int, content: bytes) -> PostMppProbeErrorBody:
        match status_code:
            case 402:
                return RawError(status_code, content)
            case _:
                return RawError(status_code, content)


post_mpp_probe_error_mapper: Final[ErrorMapper[PostMppProbeErrorBody]] = _PostMppProbeError()
