from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class StatusSubscriptionResponse(str, Enum):
    ACTIVE = "active"
    PAST_DUE = "past_due"
    PAUSED = "paused"
    CANCELLED = "cancelled"

    __str__ = str.__str__


StatusSubscriptionResponseOrStr: TypeAlias = Annotated[
    StatusSubscriptionResponse | str, open_enum_validator(StatusSubscriptionResponse)
]
