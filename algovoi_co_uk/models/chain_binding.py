from __future__ import annotations

from typing import Any

from typing_extensions import NotRequired, TypedDict

from ..core import SdkBaseModel


class ChainBinding(SdkBaseModel):
    """Offline-verifiable chain evidence for a settled payment."""

    scheme: str = "avm-proofpack/1"
    bundle_sha256: str
    """sha256 hex of the canonical bundle file bytes"""

    bundle: dict[str, Any]
    """The avm-proofpack state-proof evidence bundle"""


class ChainBindingDict(TypedDict):
    scheme: NotRequired[str]
    bundle_sha256: str
    bundle: dict[str, Any]
