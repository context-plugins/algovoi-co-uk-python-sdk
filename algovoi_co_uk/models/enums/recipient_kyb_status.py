from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class RecipientKybStatus(str, Enum):
    UNKNOWN = "unknown"
    TRIAL = "trial"
    APPROVED = "approved"
    REJECTED = "rejected"

    __str__ = str.__str__


RecipientKybStatusOrStr: TypeAlias = Annotated[RecipientKybStatus | str, open_enum_validator(RecipientKybStatus)]
