from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class FxLockPolicy(str, Enum):
    SEND = "send"
    PAYMENT = "payment"

    __str__ = str.__str__


FxLockPolicyOrStr: TypeAlias = Annotated[FxLockPolicy | str, open_enum_validator(FxLockPolicy)]
