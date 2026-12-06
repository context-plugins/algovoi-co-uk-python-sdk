from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class OnFail(str, Enum):
    CANCEL = "cancel"
    PAST_DUE = "past_due"

    __str__ = str.__str__


OnFailOrStr: TypeAlias = Annotated[OnFail | str, open_enum_validator(OnFail)]
