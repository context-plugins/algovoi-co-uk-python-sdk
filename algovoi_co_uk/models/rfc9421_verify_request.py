from __future__ import annotations

from typing_extensions import NotRequired, TypedDict

from ..core import SdkBaseModel


class Rfc9421VerifyRequest(SdkBaseModel):
    method: str
    """HTTP method (e.g. POST)"""

    authority: str
    """HTTP authority (host[:port])"""

    path: str
    """Request path + query (e.g. /checkout?token=abc)"""

    scheme: str = "https"
    """URI scheme"""

    headers: dict[str, str]
    """All HTTP headers as a flat dict (lowercase keys). Must include 'signature-input' and 'signature'. Include
    'content-digest' when require_content_digest=true."""

    body_b64: str = ""
    """Request body, base64-encoded. Empty string for requests with no body."""

    public_key_hex: str
    """Ed25519 public key as 64-char hex (32 bytes). Must match the keyid used when signing."""

    require_content_digest: bool = True
    """If true, verify Content-Digest header against the body. Set false for GET/HEAD requests."""

    mode: str = "rfc9421"
    """'rfc9421' (default) for RFC 9421 §2.5 compliant signing base. 'algovoi-v0' for legacy format used in
    rfc9421_proxy_chain_v0 conformance vectors."""


class Rfc9421VerifyRequestDict(TypedDict):
    method: str
    authority: str
    path: str
    scheme: NotRequired[str]
    headers: dict[str, str]
    body_b64: NotRequired[str]
    public_key_hex: str
    require_content_digest: NotRequired[bool]
    mode: NotRequired[str]
