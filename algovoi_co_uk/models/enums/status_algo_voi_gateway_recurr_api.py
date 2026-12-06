from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class StatusAlgoVoiGatewayRecurrApi(str, Enum):
    PENDING = "pending"
    PAID = "paid"
    MISSED = "missed"
    RETRYING = "retrying"

    __str__ = str.__str__


StatusAlgoVoiGatewayRecurrApiOrStr: TypeAlias = Annotated[
    StatusAlgoVoiGatewayRecurrApi | str, open_enum_validator(StatusAlgoVoiGatewayRecurrApi)
]
