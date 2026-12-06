from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class RiskTier(str, Enum):
    LOW = "low"
    MEDIUM = "medium"
    HIGH = "high"
    RESTRICTED = "restricted"
    UNKNOWN = "unknown"

    __str__ = str.__str__


RiskTierOrStr: TypeAlias = Annotated[RiskTier | str, open_enum_validator(RiskTier)]
