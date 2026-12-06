from __future__ import annotations

from dataclasses import dataclass
from typing import Final, TypeAlias

from ..core import ErrorMapper, RawError

MppProbeMppProbeDeleteErrorBody: TypeAlias = RawError


@dataclass(frozen=True, slots=True)
class _MppProbeMppProbeDeleteError:
    def map(self, status_code: int, content: bytes) -> MppProbeMppProbeDeleteErrorBody:
        match status_code:
            case 402:
                return RawError(status_code, content)
            case _:
                return RawError(status_code, content)


mpp_probe_mpp_probe_delete_error_mapper: Final[
    ErrorMapper[MppProbeMppProbeDeleteErrorBody]
] = _MppProbeMppProbeDeleteError()
