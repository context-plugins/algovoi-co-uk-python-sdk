from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class CycleAnchor(str, Enum):
    ANNIVERSARY = "anniversary"
    CALENDAR = "calendar"

    __str__ = str.__str__


CycleAnchorOrStr: TypeAlias = Annotated[CycleAnchor | str, open_enum_validator(CycleAnchor)]
