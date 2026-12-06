from __future__ import annotations

from pydantic import ConfigDict
from typing_extensions import TypedDict

from ..core import SdkBaseModel


class ChallengeRequest(SdkBaseModel):
    """Tenant-agnostic. Wallet alone is the identity for Recurr customer auth.

    Per-chain address shapes:
      - EVM (Base, Tempo, etc.): 0x + 40 hex chars (42 total)
      - Algorand / VOI: base32 with checksum (58 total)
      - Solana: base58 (32-44 chars)
      - Stellar: G... StrKey (56 total)
      - Hedera: shard.realm.num (>= 6 chars, e.g. ``0.0.0``)"""

    model_config = ConfigDict(extra="forbid")

    chain: str
    wallet_address: str


class ChallengeRequestDict(TypedDict):
    chain: str
    wallet_address: str
