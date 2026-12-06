from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class StatusAlgoVoiGatewayRecurringApi(str, Enum):
    PENDING = "pending"
    ACTIVE = "active"
    DEPLETED = "depleted"
    REVOKED = "revoked"
    PAUSED = "paused"
    ERRORED = "errored"

    __str__ = str.__str__


StatusAlgoVoiGatewayRecurringApiOrStr: TypeAlias = Annotated[
    StatusAlgoVoiGatewayRecurringApi | str, open_enum_validator(StatusAlgoVoiGatewayRecurringApi)
]
