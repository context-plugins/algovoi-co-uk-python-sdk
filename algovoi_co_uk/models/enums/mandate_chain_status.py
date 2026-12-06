from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class MandateChainStatus(str, Enum):
    INTENT_ACCEPTED = "intent_accepted"
    CART_LOCKED = "cart_locked"
    PENDING_USER_CONFIRMATION = "pending_user_confirmation"
    PAYMENT_INITIATED = "payment_initiated"
    CONFIRMED = "confirmed"
    EXPIRED = "expired"
    FAILED = "failed"

    __str__ = str.__str__


MandateChainStatusOrStr: TypeAlias = Annotated[MandateChainStatus | str, open_enum_validator(MandateChainStatus)]
