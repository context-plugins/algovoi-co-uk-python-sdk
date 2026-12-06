from __future__ import annotations

from typing_extensions import TypedDict

from ..core import SdkBaseModel


class ActionRefRequest(SdkBaseModel):
    agent_id: str
    """DID or URL identifying the agent (e.g. did:web:api.example.com)"""

    action_type: str
    """Dot-namespaced action class (e.g. payment.authorize)"""

    scope: str
    """Chain-scoped target (e.g. base:0xabc...)"""

    timestamp_ms: int
    """Unix timestamp in integer milliseconds — NOT float"""


class ActionRefRequestDict(TypedDict):
    agent_id: str
    action_type: str
    scope: str
    timestamp_ms: int
