from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class StatusAp2IntentResponse(str, Enum):
    ACCEPTED = "accepted"

    __str__ = str.__str__


StatusAp2IntentResponseOrStr: TypeAlias = Annotated[
    StatusAp2IntentResponse | str, open_enum_validator(StatusAp2IntentResponse)
]
