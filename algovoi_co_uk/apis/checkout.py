from __future__ import annotations

from typing import Any
from uuid import UUID, uuid4

from ..core import (
    ApiResult,
    AsyncRawClient,
    AsyncRequestOptionsOrDict,
    BaseRawResponse,
    RawClient,
    RequestOptionsOrDict,
    async_json_decoder,
    json_body,
    json_decoder,
    param,
    unwrap,
)
from ..errors.abandon_checkout_checkout_token_abandon_post_error import (
    AbandonCheckoutCheckoutTokenAbandonPostErrorBody,
    abandon_checkout_checkout_token_abandon_post_error_mapper,
)
from ..errors.cancel_checkout_checkout_token_cancel_post_error import (
    CancelCheckoutCheckoutTokenCancelPostErrorBody,
    cancel_checkout_checkout_token_cancel_post_error_mapper,
)
from ..errors.checkout_build_txn_checkout_token_build_txn_get_error import (
    CheckoutBuildTxnCheckoutTokenBuildTxnGetErrorBody,
    checkout_build_txn_checkout_token_build_txn_get_error_mapper,
)
from ..errors.checkout_qr_checkout_token_qr_get_error import (
    CheckoutQrCheckoutTokenQrGetErrorBody,
    checkout_qr_checkout_token_qr_get_error_mapper,
)
from ..errors.checkout_status_checkout_token_status_get_error import (
    CheckoutStatusCheckoutTokenStatusGetErrorBody,
    checkout_status_checkout_token_status_get_error_mapper,
)
from ..errors.checkout_submit_txn_checkout_token_submit_txn_post_error import (
    CheckoutSubmitTxnCheckoutTokenSubmitTxnPostErrorBody,
    checkout_submit_txn_checkout_token_submit_txn_post_error_mapper,
)
from ..errors.detect_payment_checkout_token_detect_get_error import (
    DetectPaymentCheckoutTokenDetectGetErrorBody,
    detect_payment_checkout_token_detect_get_error_mapper,
)
from ..errors.submit_sponsored_checkout_token_submit_sponsored_post_error import (
    SubmitSponsoredCheckoutTokenSubmitSponsoredPostErrorBody,
    submit_sponsored_checkout_token_submit_sponsored_post_error_mapper,
)
from ..errors.verify_checkout_checkout_token_verify_post_error import (
    VerifyCheckoutCheckoutTokenVerifyPostErrorBody,
    verify_checkout_checkout_token_verify_post_error_mapper,
)
from ..errors.xchain_bridge_info_checkout_token_xchain_bridge_info_get_error import (
    XchainBridgeInfoCheckoutTokenXchainBridgeInfoGetErrorBody,
    xchain_bridge_info_checkout_token_xchain_bridge_info_get_error_mapper,
)
from ..errors.xchain_bridge_send_checkout_token_xchain_bridge_send_post_error import (
    XchainBridgeSendCheckoutTokenXchainBridgeSendPostErrorBody,
    xchain_bridge_send_checkout_token_xchain_bridge_send_post_error_mapper,
)
from ..errors.xchain_bridge_status_checkout_token_xchain_bridge_status_tx_hash_get_error import (
    XchainBridgeStatusCheckoutTokenXchainBridgeStatusTxHashGetErrorBody,
    xchain_bridge_status_checkout_token_xchain_bridge_status_tx_hash_get_error_mapper,
)
from ..errors.xchain_optin_submit_checkout_token_xchain_optin_submit_post_error import (
    XchainOptinSubmitCheckoutTokenXchainOptinSubmitPostErrorBody,
    xchain_optin_submit_checkout_token_xchain_optin_submit_post_error_mapper,
)
from ..errors.xchain_prepare_checkout_token_xchain_prepare_post_error import (
    XchainPrepareCheckoutTokenXchainPreparePostErrorBody,
    xchain_prepare_checkout_token_xchain_prepare_post_error_mapper,
)
from ..errors.xchain_prepare_optin_checkout_token_xchain_prepare_optin_post_error import (
    XchainPrepareOptinCheckoutTokenXchainPrepareOptinPostErrorBody,
    xchain_prepare_optin_checkout_token_xchain_prepare_optin_post_error_mapper,
)
from ..errors.xchain_source_tx_recorded_checkout_token_xchain_source_tx_recorded_post_error import (
    XchainSourceTxRecordedCheckoutTokenXchainSourceTxRecordedPostErrorBody,
    xchain_source_tx_recorded_checkout_token_xchain_source_tx_recorded_post_error_mapper,
)
from ..errors.xchain_submit_checkout_token_xchain_submit_post_error import (
    XchainSubmitCheckoutTokenXchainSubmitPostErrorBody,
    xchain_submit_checkout_token_xchain_submit_post_error_mapper,
)
from ..models.cancel_checkout_request import CancelCheckoutRequest, CancelCheckoutRequestDict
from ..models.checkout_verify_request import CheckoutVerifyRequest, CheckoutVerifyRequestDict
from ..models.checkout_verify_response import CheckoutVerifyResponse
from ..server.server import Server


class Checkout:
    def __init__(self, client: RawClient, server: Server) -> None:
        self._with_raw_response = CheckoutWithRawResponse(client, server)

    def abandon_checkout_checkout_token_abandon_post(
        self, token: str, *, request_options: RequestOptionsOrDict | None = None
    ) -> Any:
        """Customer-initiated checkout abandonment.

        No ``cancel_secret`` required: anyone who has the checkout URL can already walk away from their own checkout.
        This endpoint just makes the abandonment EXPLICIT to the platform — without it, the merchant order stays in
        ``Pending`` indefinitely, and OpenCart's ``algovoi.callback`` polling our ``/status`` would still see
        ``active``, leading to confusing UX where a cancelled checkout returns to the merchant's checkout page instead
        of the merchant's "order cancelled" page.

        Only ``active`` links can be abandoned:
        * ``paid`` → 409 Conflict (let the JS show "Payment confirmed" instead)
        * ``cancelled``→ 200 (idempotent — already cancelled)
        * ``expired`` → 410 Gone

        On success: marks ``link.status = 'cancelled'`` AND notifies the merchant platform (OpenCart etc.) to mark the
        order as Cancelled on their side. Always returns the redirect_url so the JS can wire the "Return to store" link
        target.

        Args:
            token: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Successful Response

        Raises:
            ApiError: Validation Error ``error`` is ``HttpValidationError | RawError``."""
        return unwrap(
            self._with_raw_response.abandon_checkout_checkout_token_abandon_post(token, request_options=request_options)
        )

    def cancel_checkout_checkout_token_cancel_post(
        self,
        token: str,
        body: CancelCheckoutRequest | CancelCheckoutRequestDict,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> Any:
        """Cancel an active checkout link. Sets status to 'cancelled'.

        F5 security fix: requires cancel_secret in the request body. The secret is generated at link-creation time and
        returned to the merchant only — it is never embedded in the public checkout page. This prevents an attacker who
        merely knows the checkout URL from cancelling the link.

        Only active links can be cancelled. Paid/expired/already-cancelled links return 409/410. Returns redirect_url so
        callers can redirect customers.

        Args:
            token: Value sent with the request.
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Successful Response

        Raises:
            ApiError: Validation Error ``error`` is ``HttpValidationError | RawError``."""
        return unwrap(
            self._with_raw_response.cancel_checkout_checkout_token_cancel_post(
                token, body, request_options=request_options
            ),
        )

    def checkout_build_txn_checkout_token_build_txn_get(
        self, token: str, sender: str, *, request_options: RequestOptionsOrDict | None = None
    ) -> Any:
        """Build an unsigned Algorand/VOI transaction for WalletConnect signing. Caller supplies ?sender=. Returns
        {unsigned_txn: } ready to pass straight to algo_signTxn — no algosdk needed in the browser.

        Args:
            token: Value sent with the request.
            sender: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Successful Response

        Raises:
            ApiError: Validation Error ``error`` is ``HttpValidationError | RawError``."""
        return unwrap(
            self._with_raw_response.checkout_build_txn_checkout_token_build_txn_get(
                token, sender, request_options=request_options
            ),
        )

    def checkout_qr_checkout_token_qr_get(
        self, token: str, data: str, *, request_options: RequestOptionsOrDict | None = None
    ) -> Any:
        """Generate a QR code PNG for any short string (used for WalletConnect pairing URIs). Returns image/png so the
        browser can use it as without any JS QR library.

        Args:
            token: Value sent with the request.
            data: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Successful Response

        Raises:
            ApiError: Validation Error ``error`` is ``HttpValidationError | RawError``."""
        return unwrap(
            self._with_raw_response.checkout_qr_checkout_token_qr_get(token, data, request_options=request_options)
        )

    def checkout_status_checkout_token_status_get(
        self, token: str, *, request_options: RequestOptionsOrDict | None = None
    ) -> Any:
        """Polling endpoint — returns whether the link has been paid.

        Safe to call repeatedly; does not mutate state. Returns { "status": "active"|"paid"|"expired"|"cancelled",
        "redirect_url": str|null }

        Args:
            token: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Successful Response

        Raises:
            ApiError: Validation Error ``error`` is ``HttpValidationError | RawError``."""
        return unwrap(
            self._with_raw_response.checkout_status_checkout_token_status_get(token, request_options=request_options)
        )

    def checkout_submit_txn_checkout_token_submit_txn_post(
        self, token: str, *, request_options: RequestOptionsOrDict | None = None
    ) -> Any:
        """Accept a base64-encoded signed Algorand/VOI transaction, submit it to algod, and return the tx_id for
        verification via the existing /verify endpoint.

        Args:
            token: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Successful Response

        Raises:
            ApiError: Validation Error ``error`` is ``HttpValidationError | RawError``."""
        return unwrap(
            self._with_raw_response.checkout_submit_txn_checkout_token_submit_txn_post(
                token, request_options=request_options
            ),
        )

    def detect_payment_checkout_token_detect_get(
        self, token: str, *, request_options: RequestOptionsOrDict | None = None
    ) -> Any:
        """Auto-detect inbound payment by polling the chain's indexer/mirror node.

        Supports all chains:
        - Algorand/VOI: queries indexer /v2/transactions?address=...¬e-prefix=...
        - Hedera: queries Mirror Node /api/v1/transactions?account.id=...

        Returns {"found": true, "tx_id": "..."} when detected, or {"found": false}.

        Args:
            token: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Successful Response

        Raises:
            ApiError: Validation Error ``error`` is ``HttpValidationError | RawError``."""
        return unwrap(
            self._with_raw_response.detect_payment_checkout_token_detect_get(token, request_options=request_options)
        )

    def submit_sponsored_checkout_token_submit_sponsored_post(
        self, token: str, body: dict[str, Any], *, request_options: RequestOptionsOrDict | None = None
    ) -> Any:
        """Accept a customer's signed 0-fee transaction and submit it via the tenant's sponsor wallet (atomic group fee
        pooling).

        Body: { "signed_tx": base64, "chain": "algorand-mainnet" | "voi-mainnet" }

        If the tenant has no sponsor wallet configured, returns {"error": "not_sponsored", "fallback": true} so the
        client can fall back to normal payment flow.

        Args:
            token: Value sent with the request.
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Successful Response

        Raises:
            ApiError: Validation Error ``error`` is ``HttpValidationError | RawError``."""
        return unwrap(
            self._with_raw_response.submit_sponsored_checkout_token_submit_sponsored_post(
                token, body, request_options=request_options
            ),
        )

    def verify_checkout_checkout_token_verify_post(
        self,
        token: str,
        body: CheckoutVerifyRequest | CheckoutVerifyRequestDict,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> CheckoutVerifyResponse:
        """Verify the payer's on-chain transaction and mark the payment link paid.

        The payer must have sent exactly the required amount to the receiver address on the correct chain. The
        facilitator performs the on-chain verification.

        Returns the redirect_url on success so the browser JS can redirect. Returns 422 if the transaction is invalid or
        cannot be verified. Returns 409 if the link is already paid. Returns 410 if the link is expired or cancelled.

        Args:
            token: Value sent with the request.
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Successful Response

        Raises:
            ApiError: Validation Error ``error`` is ``HttpValidationError | RawError``."""
        return unwrap(
            self._with_raw_response.verify_checkout_checkout_token_verify_post(
                token, body, request_options=request_options
            ),
        )

    def xchain_bridge_info_checkout_token_xchain_bridge_info_get(
        self, token: str, *, request_options: RequestOptionsOrDict | None = None
    ) -> Any:
        """Return all EVM chains Allbridge supports as bridge SOURCES for the tenant's configured destination chain
        (Algorand USDCa or Solana USDC), pre-computed with the exact send amount (checkout amount + bridge fee).

        Also returns the destination metadata so the frontend can render the right "USDC on " label without a second
        round-trip.

        Args:
            token: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Successful Response

        Raises:
            ApiError: Validation Error ``error`` is ``HttpValidationError | RawError``."""
        return unwrap(
            self._with_raw_response.xchain_bridge_info_checkout_token_xchain_bridge_info_get(
                token, request_options=request_options
            ),
        )

    def xchain_bridge_send_checkout_token_xchain_bridge_send_post(
        self, token: str, *, request_options: RequestOptionsOrDict | None = None
    ) -> Any:
        """Build the swapAndBridge calldata server-side and return it for MetaMask to sign.

        Body schema: Required: evm_address, chain_id, usdc_address, bridge_amount One of: algo_address (legacy field
        name, used for Algorand destination) recipient_address (preferred — works for any destination)

        Returns: { to, data, value } — pass directly to eth_sendTransaction.

        The destination chain is taken from the tenant's xchain_destination_chain setting; the frontend doesn't pass it
        (and shouldn't be allowed to, because that would let a hostile shopper redirect bridge inflow to a different
        chain).

        Args:
            token: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Successful Response

        Raises:
            ApiError: Validation Error ``error`` is ``HttpValidationError | RawError``."""
        return unwrap(
            self._with_raw_response.xchain_bridge_send_checkout_token_xchain_bridge_send_post(
                token, request_options=request_options
            ),
        )

    def xchain_bridge_status_checkout_token_xchain_bridge_status_tx_hash_get(
        self, token: str, tx_hash: str, *, request_options: RequestOptionsOrDict | None = None
    ) -> Any:
        """Poll Allbridge for cross-chain transfer completion + advance the bridge-attempt lifecycle.

        Reads ``tx_hash`` as the SOURCE-chain tx (the one MetaMask returned). Looks up the persisted attempt by
        source_tx_hash, polls Allbridge, and on completion records the destination tx hash on the attempt row so the
        verifier can run against the SPECIFIC dest tx (not "any matching tx in window").

        Idempotent — repeated polls only update DB state on transitions.

        Args:
            token: Value sent with the request.
            tx_hash: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Successful Response

        Raises:
            ApiError: Validation Error ``error`` is ``HttpValidationError | RawError``."""
        return unwrap(
            self._with_raw_response.xchain_bridge_status_checkout_token_xchain_bridge_status_tx_hash_get(
                token, tx_hash, request_options=request_options
            ),
        )

    def xchain_optin_submit_checkout_token_xchain_optin_submit_post(
        self, token: str, *, request_options: RequestOptionsOrDict | None = None
    ) -> Any:
        """Sign and submit the pending USDCa opt-in transaction. Body: { "evm_address": "0x...", "signature": "0x..." }
        Returns: { "optin_tx_id": "..." }

        Args:
            token: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Successful Response

        Raises:
            ApiError: Validation Error ``error`` is ``HttpValidationError | RawError``."""
        return unwrap(
            self._with_raw_response.xchain_optin_submit_checkout_token_xchain_optin_submit_post(
                token, request_options=request_options
            ),
        )

    def xchain_prepare_checkout_token_xchain_prepare_post(
        self, token: str, *, request_options: RequestOptionsOrDict | None = None
    ) -> Any:
        """Derive the Algorand LogicSig address for an EVM wallet and check funding. If sufficiently funded, builds the
        unsigned payment tx ready for EIP-712 signing. Body: { "evm_address": "0x..." }

        Args:
            token: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Successful Response

        Raises:
            ApiError: Validation Error ``error`` is ``HttpValidationError | RawError``."""
        return unwrap(
            self._with_raw_response.xchain_prepare_checkout_token_xchain_prepare_post(
                token, request_options=request_options
            ),
        )

    def xchain_prepare_optin_checkout_token_xchain_prepare_optin_post(
        self, token: str, *, request_options: RequestOptionsOrDict | None = None
    ) -> Any:
        """Fund the LogicSig address from the platform sponsor wallet and build an unsigned USDCa opt-in transaction for
        EIP-712 signing. Body: { "evm_address": "0x..." } Returns: { "eip712_message": {...} }

        Args:
            token: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Successful Response

        Raises:
            ApiError: Validation Error ``error`` is ``HttpValidationError | RawError``."""
        return unwrap(
            self._with_raw_response.xchain_prepare_optin_checkout_token_xchain_prepare_optin_post(
                token, request_options=request_options
            ),
        )

    def xchain_source_tx_recorded_checkout_token_xchain_source_tx_recorded_post(
        self, token: str, *, request_options: RequestOptionsOrDict | None = None
    ) -> Any:
        """Called by the frontend immediately after MetaMask returns a tx hash for the swapAndBridge call. Records the
        source_tx_hash on the bridge-attempt row, advancing its state from ``pending_signature`` to ``pending_bridge``.

        Body: { attempt_id: int, source_tx_hash: str }

        Idempotent: re-POSTing with the same source_tx_hash for the same attempt is a no-op. Mismatched source_tx_hash
        on a row that already has one is rejected with 400 — exactly one source tx per attempt.

        Per Comet review 2026-05-04 — without this, AlgoVoi can't reconcile Allbridge's destination tx back to the
        shopper's checkout.

        Args:
            token: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Successful Response

        Raises:
            ApiError: Validation Error ``error`` is ``HttpValidationError | RawError``."""
        return unwrap(
            self._with_raw_response.xchain_source_tx_recorded_checkout_token_xchain_source_tx_recorded_post(
                token, request_options=request_options
            ),
        )

    def xchain_submit_checkout_token_xchain_submit_post(
        self, token: str, *, request_options: RequestOptionsOrDict | None = None
    ) -> Any:
        """Sign and submit the pending xChain transaction using the EVM wallet's EIP-712 signature. Body: {
        "evm_address": "0x...", "signature": "0x..." } Returns { "tx_id": "..." }

        Args:
            token: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Successful Response

        Raises:
            ApiError: Validation Error ``error`` is ``HttpValidationError | RawError``."""
        return unwrap(
            self._with_raw_response.xchain_submit_checkout_token_xchain_submit_post(
                token, request_options=request_options
            ),
        )

    @property
    def with_raw_response(self) -> CheckoutWithRawResponse:
        return self._with_raw_response


class AsyncCheckout:
    def __init__(self, client: AsyncRawClient, server: Server) -> None:
        self._with_raw_response = AsyncCheckoutWithRawResponse(client, server)

    async def abandon_checkout_checkout_token_abandon_post(
        self, token: str, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> Any:
        """Customer-initiated checkout abandonment.

        No ``cancel_secret`` required: anyone who has the checkout URL can already walk away from their own checkout.
        This endpoint just makes the abandonment EXPLICIT to the platform — without it, the merchant order stays in
        ``Pending`` indefinitely, and OpenCart's ``algovoi.callback`` polling our ``/status`` would still see
        ``active``, leading to confusing UX where a cancelled checkout returns to the merchant's checkout page instead
        of the merchant's "order cancelled" page.

        Only ``active`` links can be abandoned:
        * ``paid`` → 409 Conflict (let the JS show "Payment confirmed" instead)
        * ``cancelled``→ 200 (idempotent — already cancelled)
        * ``expired`` → 410 Gone

        On success: marks ``link.status = 'cancelled'`` AND notifies the merchant platform (OpenCart etc.) to mark the
        order as Cancelled on their side. Always returns the redirect_url so the JS can wire the "Return to store" link
        target.

        Args:
            token: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Successful Response

        Raises:
            ApiError: Validation Error ``error`` is ``HttpValidationError | RawError``."""
        return unwrap(
            await self._with_raw_response.abandon_checkout_checkout_token_abandon_post(
                token, request_options=request_options
            ),
        )

    async def cancel_checkout_checkout_token_cancel_post(
        self,
        token: str,
        body: CancelCheckoutRequest | CancelCheckoutRequestDict,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> Any:
        """Cancel an active checkout link. Sets status to 'cancelled'.

        F5 security fix: requires cancel_secret in the request body. The secret is generated at link-creation time and
        returned to the merchant only — it is never embedded in the public checkout page. This prevents an attacker who
        merely knows the checkout URL from cancelling the link.

        Only active links can be cancelled. Paid/expired/already-cancelled links return 409/410. Returns redirect_url so
        callers can redirect customers.

        Args:
            token: Value sent with the request.
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Successful Response

        Raises:
            ApiError: Validation Error ``error`` is ``HttpValidationError | RawError``."""
        return unwrap(
            await self._with_raw_response.cancel_checkout_checkout_token_cancel_post(
                token, body, request_options=request_options
            ),
        )

    async def checkout_build_txn_checkout_token_build_txn_get(
        self, token: str, sender: str, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> Any:
        """Build an unsigned Algorand/VOI transaction for WalletConnect signing. Caller supplies ?sender=. Returns
        {unsigned_txn: } ready to pass straight to algo_signTxn — no algosdk needed in the browser.

        Args:
            token: Value sent with the request.
            sender: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Successful Response

        Raises:
            ApiError: Validation Error ``error`` is ``HttpValidationError | RawError``."""
        return unwrap(
            await self._with_raw_response.checkout_build_txn_checkout_token_build_txn_get(
                token, sender, request_options=request_options
            ),
        )

    async def checkout_qr_checkout_token_qr_get(
        self, token: str, data: str, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> Any:
        """Generate a QR code PNG for any short string (used for WalletConnect pairing URIs). Returns image/png so the
        browser can use it as without any JS QR library.

        Args:
            token: Value sent with the request.
            data: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Successful Response

        Raises:
            ApiError: Validation Error ``error`` is ``HttpValidationError | RawError``."""
        return unwrap(
            await self._with_raw_response.checkout_qr_checkout_token_qr_get(
                token, data, request_options=request_options
            ),
        )

    async def checkout_status_checkout_token_status_get(
        self, token: str, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> Any:
        """Polling endpoint — returns whether the link has been paid.

        Safe to call repeatedly; does not mutate state. Returns { "status": "active"|"paid"|"expired"|"cancelled",
        "redirect_url": str|null }

        Args:
            token: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Successful Response

        Raises:
            ApiError: Validation Error ``error`` is ``HttpValidationError | RawError``."""
        return unwrap(
            await self._with_raw_response.checkout_status_checkout_token_status_get(
                token, request_options=request_options
            ),
        )

    async def checkout_submit_txn_checkout_token_submit_txn_post(
        self, token: str, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> Any:
        """Accept a base64-encoded signed Algorand/VOI transaction, submit it to algod, and return the tx_id for
        verification via the existing /verify endpoint.

        Args:
            token: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Successful Response

        Raises:
            ApiError: Validation Error ``error`` is ``HttpValidationError | RawError``."""
        return unwrap(
            await self._with_raw_response.checkout_submit_txn_checkout_token_submit_txn_post(
                token, request_options=request_options
            ),
        )

    async def detect_payment_checkout_token_detect_get(
        self, token: str, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> Any:
        """Auto-detect inbound payment by polling the chain's indexer/mirror node.

        Supports all chains:
        - Algorand/VOI: queries indexer /v2/transactions?address=...¬e-prefix=...
        - Hedera: queries Mirror Node /api/v1/transactions?account.id=...

        Returns {"found": true, "tx_id": "..."} when detected, or {"found": false}.

        Args:
            token: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Successful Response

        Raises:
            ApiError: Validation Error ``error`` is ``HttpValidationError | RawError``."""
        return unwrap(
            await self._with_raw_response.detect_payment_checkout_token_detect_get(
                token, request_options=request_options
            ),
        )

    async def submit_sponsored_checkout_token_submit_sponsored_post(
        self, token: str, body: dict[str, Any], *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> Any:
        """Accept a customer's signed 0-fee transaction and submit it via the tenant's sponsor wallet (atomic group fee
        pooling).

        Body: { "signed_tx": base64, "chain": "algorand-mainnet" | "voi-mainnet" }

        If the tenant has no sponsor wallet configured, returns {"error": "not_sponsored", "fallback": true} so the
        client can fall back to normal payment flow.

        Args:
            token: Value sent with the request.
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Successful Response

        Raises:
            ApiError: Validation Error ``error`` is ``HttpValidationError | RawError``."""
        return unwrap(
            await self._with_raw_response.submit_sponsored_checkout_token_submit_sponsored_post(
                token, body, request_options=request_options
            ),
        )

    async def verify_checkout_checkout_token_verify_post(
        self,
        token: str,
        body: CheckoutVerifyRequest | CheckoutVerifyRequestDict,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> CheckoutVerifyResponse:
        """Verify the payer's on-chain transaction and mark the payment link paid.

        The payer must have sent exactly the required amount to the receiver address on the correct chain. The
        facilitator performs the on-chain verification.

        Returns the redirect_url on success so the browser JS can redirect. Returns 422 if the transaction is invalid or
        cannot be verified. Returns 409 if the link is already paid. Returns 410 if the link is expired or cancelled.

        Args:
            token: Value sent with the request.
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Successful Response

        Raises:
            ApiError: Validation Error ``error`` is ``HttpValidationError | RawError``."""
        return unwrap(
            await self._with_raw_response.verify_checkout_checkout_token_verify_post(
                token, body, request_options=request_options
            ),
        )

    async def xchain_bridge_info_checkout_token_xchain_bridge_info_get(
        self, token: str, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> Any:
        """Return all EVM chains Allbridge supports as bridge SOURCES for the tenant's configured destination chain
        (Algorand USDCa or Solana USDC), pre-computed with the exact send amount (checkout amount + bridge fee).

        Also returns the destination metadata so the frontend can render the right "USDC on " label without a second
        round-trip.

        Args:
            token: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Successful Response

        Raises:
            ApiError: Validation Error ``error`` is ``HttpValidationError | RawError``."""
        return unwrap(
            await self._with_raw_response.xchain_bridge_info_checkout_token_xchain_bridge_info_get(
                token, request_options=request_options
            ),
        )

    async def xchain_bridge_send_checkout_token_xchain_bridge_send_post(
        self, token: str, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> Any:
        """Build the swapAndBridge calldata server-side and return it for MetaMask to sign.

        Body schema: Required: evm_address, chain_id, usdc_address, bridge_amount One of: algo_address (legacy field
        name, used for Algorand destination) recipient_address (preferred — works for any destination)

        Returns: { to, data, value } — pass directly to eth_sendTransaction.

        The destination chain is taken from the tenant's xchain_destination_chain setting; the frontend doesn't pass it
        (and shouldn't be allowed to, because that would let a hostile shopper redirect bridge inflow to a different
        chain).

        Args:
            token: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Successful Response

        Raises:
            ApiError: Validation Error ``error`` is ``HttpValidationError | RawError``."""
        return unwrap(
            await self._with_raw_response.xchain_bridge_send_checkout_token_xchain_bridge_send_post(
                token, request_options=request_options
            ),
        )

    async def xchain_bridge_status_checkout_token_xchain_bridge_status_tx_hash_get(
        self, token: str, tx_hash: str, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> Any:
        """Poll Allbridge for cross-chain transfer completion + advance the bridge-attempt lifecycle.

        Reads ``tx_hash`` as the SOURCE-chain tx (the one MetaMask returned). Looks up the persisted attempt by
        source_tx_hash, polls Allbridge, and on completion records the destination tx hash on the attempt row so the
        verifier can run against the SPECIFIC dest tx (not "any matching tx in window").

        Idempotent — repeated polls only update DB state on transitions.

        Args:
            token: Value sent with the request.
            tx_hash: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Successful Response

        Raises:
            ApiError: Validation Error ``error`` is ``HttpValidationError | RawError``."""
        return unwrap(
            await self._with_raw_response.xchain_bridge_status_checkout_token_xchain_bridge_status_tx_hash_get(
                token, tx_hash, request_options=request_options
            ),
        )

    async def xchain_optin_submit_checkout_token_xchain_optin_submit_post(
        self, token: str, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> Any:
        """Sign and submit the pending USDCa opt-in transaction. Body: { "evm_address": "0x...", "signature": "0x..." }
        Returns: { "optin_tx_id": "..." }

        Args:
            token: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Successful Response

        Raises:
            ApiError: Validation Error ``error`` is ``HttpValidationError | RawError``."""
        return unwrap(
            await self._with_raw_response.xchain_optin_submit_checkout_token_xchain_optin_submit_post(
                token, request_options=request_options
            ),
        )

    async def xchain_prepare_checkout_token_xchain_prepare_post(
        self, token: str, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> Any:
        """Derive the Algorand LogicSig address for an EVM wallet and check funding. If sufficiently funded, builds the
        unsigned payment tx ready for EIP-712 signing. Body: { "evm_address": "0x..." }

        Args:
            token: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Successful Response

        Raises:
            ApiError: Validation Error ``error`` is ``HttpValidationError | RawError``."""
        return unwrap(
            await self._with_raw_response.xchain_prepare_checkout_token_xchain_prepare_post(
                token, request_options=request_options
            ),
        )

    async def xchain_prepare_optin_checkout_token_xchain_prepare_optin_post(
        self, token: str, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> Any:
        """Fund the LogicSig address from the platform sponsor wallet and build an unsigned USDCa opt-in transaction for
        EIP-712 signing. Body: { "evm_address": "0x..." } Returns: { "eip712_message": {...} }

        Args:
            token: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Successful Response

        Raises:
            ApiError: Validation Error ``error`` is ``HttpValidationError | RawError``."""
        return unwrap(
            await self._with_raw_response.xchain_prepare_optin_checkout_token_xchain_prepare_optin_post(
                token, request_options=request_options
            ),
        )

    async def xchain_source_tx_recorded_checkout_token_xchain_source_tx_recorded_post(
        self, token: str, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> Any:
        """Called by the frontend immediately after MetaMask returns a tx hash for the swapAndBridge call. Records the
        source_tx_hash on the bridge-attempt row, advancing its state from ``pending_signature`` to ``pending_bridge``.

        Body: { attempt_id: int, source_tx_hash: str }

        Idempotent: re-POSTing with the same source_tx_hash for the same attempt is a no-op. Mismatched source_tx_hash
        on a row that already has one is rejected with 400 — exactly one source tx per attempt.

        Per Comet review 2026-05-04 — without this, AlgoVoi can't reconcile Allbridge's destination tx back to the
        shopper's checkout.

        Args:
            token: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Successful Response

        Raises:
            ApiError: Validation Error ``error`` is ``HttpValidationError | RawError``."""
        return unwrap(
            await self._with_raw_response.xchain_source_tx_recorded_checkout_token_xchain_source_tx_recorded_post(
                token, request_options=request_options
            ),
        )

    async def xchain_submit_checkout_token_xchain_submit_post(
        self, token: str, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> Any:
        """Sign and submit the pending xChain transaction using the EVM wallet's EIP-712 signature. Body: {
        "evm_address": "0x...", "signature": "0x..." } Returns { "tx_id": "..." }

        Args:
            token: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Successful Response

        Raises:
            ApiError: Validation Error ``error`` is ``HttpValidationError | RawError``."""
        return unwrap(
            await self._with_raw_response.xchain_submit_checkout_token_xchain_submit_post(
                token, request_options=request_options
            ),
        )

    @property
    def with_raw_response(self) -> AsyncCheckoutWithRawResponse:
        return self._with_raw_response


class CheckoutWithRawResponse(BaseRawResponse[RawClient, Server]):
    def abandon_checkout_checkout_token_abandon_post(
        self, token: str, *, request_options: RequestOptionsOrDict | None = None
    ) -> ApiResult[Any, AbandonCheckoutCheckoutTokenAbandonPostErrorBody]:
        """Customer-initiated checkout abandonment.

        No ``cancel_secret`` required: anyone who has the checkout URL can already walk away from their own checkout.
        This endpoint just makes the abandonment EXPLICIT to the platform — without it, the merchant order stays in
        ``Pending`` indefinitely, and OpenCart's ``algovoi.callback`` polling our ``/status`` would still see
        ``active``, leading to confusing UX where a cancelled checkout returns to the merchant's checkout page instead
        of the merchant's "order cancelled" page.

        Only ``active`` links can be abandoned:
        * ``paid`` → 409 Conflict (let the JS show "Payment confirmed" instead)
        * ``cancelled``→ 200 (idempotent — already cancelled)
        * ``expired`` → 410 Gone

        On success: marks ``link.status = 'cancelled'`` AND notifies the merchant platform (OpenCart etc.) to mark the
        order as Cancelled on their side. Always returns the redirect_url so the JS can wire the "Return to store" link
        target.

        Args:
            token: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/checkout/{token}/abandon"),
            path_params=[param[str]("token", token)],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            decoder=json_decoder[Any],
            error_mapper=abandon_checkout_checkout_token_abandon_post_error_mapper,
            request_options=request_options,
        )

    def cancel_checkout_checkout_token_cancel_post(
        self,
        token: str,
        body: CancelCheckoutRequest | CancelCheckoutRequestDict,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[Any, CancelCheckoutCheckoutTokenCancelPostErrorBody]:
        """Cancel an active checkout link. Sets status to 'cancelled'.

        F5 security fix: requires cancel_secret in the request body. The secret is generated at link-creation time and
        returned to the merchant only — it is never embedded in the public checkout page. This prevents an attacker who
        merely knows the checkout URL from cancelling the link.

        Only active links can be cancelled. Paid/expired/already-cancelled links return 409/410. Returns redirect_url so
        callers can redirect customers.

        Args:
            token: Value sent with the request.
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/checkout/{token}/cancel"),
            path_params=[param[str]("token", token)],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[CancelCheckoutRequest | CancelCheckoutRequestDict](body),
            decoder=json_decoder[Any],
            error_mapper=cancel_checkout_checkout_token_cancel_post_error_mapper,
            request_options=request_options,
        )

    def checkout_build_txn_checkout_token_build_txn_get(
        self, token: str, sender: str, *, request_options: RequestOptionsOrDict | None = None
    ) -> ApiResult[Any, CheckoutBuildTxnCheckoutTokenBuildTxnGetErrorBody]:
        """Build an unsigned Algorand/VOI transaction for WalletConnect signing. Caller supplies ?sender=. Returns
        {unsigned_txn: } ready to pass straight to algo_signTxn — no algosdk needed in the browser.

        Args:
            token: Value sent with the request.
            sender: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="GET",
            url_template=self._server.default("/checkout/{token}/build-txn"),
            path_params=[param[str]("token", token)],
            query_params=[param[str]("sender", sender)],
            decoder=json_decoder[Any],
            error_mapper=checkout_build_txn_checkout_token_build_txn_get_error_mapper,
            request_options=request_options,
        )

    def checkout_qr_checkout_token_qr_get(
        self, token: str, data: str, *, request_options: RequestOptionsOrDict | None = None
    ) -> ApiResult[Any, CheckoutQrCheckoutTokenQrGetErrorBody]:
        """Generate a QR code PNG for any short string (used for WalletConnect pairing URIs). Returns image/png so the
        browser can use it as without any JS QR library.

        Args:
            token: Value sent with the request.
            data: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="GET",
            url_template=self._server.default("/checkout/{token}/qr"),
            path_params=[param[str]("token", token)],
            query_params=[param[str]("data", data)],
            decoder=json_decoder[Any],
            error_mapper=checkout_qr_checkout_token_qr_get_error_mapper,
            request_options=request_options,
        )

    def checkout_status_checkout_token_status_get(
        self, token: str, *, request_options: RequestOptionsOrDict | None = None
    ) -> ApiResult[Any, CheckoutStatusCheckoutTokenStatusGetErrorBody]:
        """Polling endpoint — returns whether the link has been paid.

        Safe to call repeatedly; does not mutate state. Returns { "status": "active"|"paid"|"expired"|"cancelled",
        "redirect_url": str|null }

        Args:
            token: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="GET",
            url_template=self._server.default("/checkout/{token}/status"),
            path_params=[param[str]("token", token)],
            decoder=json_decoder[Any],
            error_mapper=checkout_status_checkout_token_status_get_error_mapper,
            request_options=request_options,
        )

    def checkout_submit_txn_checkout_token_submit_txn_post(
        self, token: str, *, request_options: RequestOptionsOrDict | None = None
    ) -> ApiResult[Any, CheckoutSubmitTxnCheckoutTokenSubmitTxnPostErrorBody]:
        """Accept a base64-encoded signed Algorand/VOI transaction, submit it to algod, and return the tx_id for
        verification via the existing /verify endpoint.

        Args:
            token: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/checkout/{token}/submit-txn"),
            path_params=[param[str]("token", token)],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            decoder=json_decoder[Any],
            error_mapper=checkout_submit_txn_checkout_token_submit_txn_post_error_mapper,
            request_options=request_options,
        )

    def detect_payment_checkout_token_detect_get(
        self, token: str, *, request_options: RequestOptionsOrDict | None = None
    ) -> ApiResult[Any, DetectPaymentCheckoutTokenDetectGetErrorBody]:
        """Auto-detect inbound payment by polling the chain's indexer/mirror node.

        Supports all chains:
        - Algorand/VOI: queries indexer /v2/transactions?address=...¬e-prefix=...
        - Hedera: queries Mirror Node /api/v1/transactions?account.id=...

        Returns {"found": true, "tx_id": "..."} when detected, or {"found": false}.

        Args:
            token: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="GET",
            url_template=self._server.default("/checkout/{token}/detect"),
            path_params=[param[str]("token", token)],
            decoder=json_decoder[Any],
            error_mapper=detect_payment_checkout_token_detect_get_error_mapper,
            request_options=request_options,
        )

    def submit_sponsored_checkout_token_submit_sponsored_post(
        self, token: str, body: dict[str, Any], *, request_options: RequestOptionsOrDict | None = None
    ) -> ApiResult[Any, SubmitSponsoredCheckoutTokenSubmitSponsoredPostErrorBody]:
        """Accept a customer's signed 0-fee transaction and submit it via the tenant's sponsor wallet (atomic group fee
        pooling).

        Body: { "signed_tx": base64, "chain": "algorand-mainnet" | "voi-mainnet" }

        If the tenant has no sponsor wallet configured, returns {"error": "not_sponsored", "fallback": true} so the
        client can fall back to normal payment flow.

        Args:
            token: Value sent with the request.
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/checkout/{token}/submit-sponsored"),
            path_params=[param[str]("token", token)],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[dict[str, Any]](body),
            decoder=json_decoder[Any],
            error_mapper=submit_sponsored_checkout_token_submit_sponsored_post_error_mapper,
            request_options=request_options,
        )

    def verify_checkout_checkout_token_verify_post(
        self,
        token: str,
        body: CheckoutVerifyRequest | CheckoutVerifyRequestDict,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[CheckoutVerifyResponse, VerifyCheckoutCheckoutTokenVerifyPostErrorBody]:
        """Verify the payer's on-chain transaction and mark the payment link paid.

        The payer must have sent exactly the required amount to the receiver address on the correct chain. The
        facilitator performs the on-chain verification.

        Returns the redirect_url on success so the browser JS can redirect. Returns 422 if the transaction is invalid or
        cannot be verified. Returns 409 if the link is already paid. Returns 410 if the link is expired or cancelled.

        Args:
            token: Value sent with the request.
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/checkout/{token}/verify"),
            path_params=[param[str]("token", token)],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[CheckoutVerifyRequest | CheckoutVerifyRequestDict](body),
            decoder=json_decoder[CheckoutVerifyResponse],
            error_mapper=verify_checkout_checkout_token_verify_post_error_mapper,
            request_options=request_options,
        )

    def xchain_bridge_info_checkout_token_xchain_bridge_info_get(
        self, token: str, *, request_options: RequestOptionsOrDict | None = None
    ) -> ApiResult[Any, XchainBridgeInfoCheckoutTokenXchainBridgeInfoGetErrorBody]:
        """Return all EVM chains Allbridge supports as bridge SOURCES for the tenant's configured destination chain
        (Algorand USDCa or Solana USDC), pre-computed with the exact send amount (checkout amount + bridge fee).

        Also returns the destination metadata so the frontend can render the right "USDC on " label without a second
        round-trip.

        Args:
            token: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="GET",
            url_template=self._server.default("/checkout/{token}/xchain/bridge-info"),
            path_params=[param[str]("token", token)],
            decoder=json_decoder[Any],
            error_mapper=xchain_bridge_info_checkout_token_xchain_bridge_info_get_error_mapper,
            request_options=request_options,
        )

    def xchain_bridge_send_checkout_token_xchain_bridge_send_post(
        self, token: str, *, request_options: RequestOptionsOrDict | None = None
    ) -> ApiResult[Any, XchainBridgeSendCheckoutTokenXchainBridgeSendPostErrorBody]:
        """Build the swapAndBridge calldata server-side and return it for MetaMask to sign.

        Body schema: Required: evm_address, chain_id, usdc_address, bridge_amount One of: algo_address (legacy field
        name, used for Algorand destination) recipient_address (preferred — works for any destination)

        Returns: { to, data, value } — pass directly to eth_sendTransaction.

        The destination chain is taken from the tenant's xchain_destination_chain setting; the frontend doesn't pass it
        (and shouldn't be allowed to, because that would let a hostile shopper redirect bridge inflow to a different
        chain).

        Args:
            token: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/checkout/{token}/xchain/bridge-send"),
            path_params=[param[str]("token", token)],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            decoder=json_decoder[Any],
            error_mapper=xchain_bridge_send_checkout_token_xchain_bridge_send_post_error_mapper,
            request_options=request_options,
        )

    def xchain_bridge_status_checkout_token_xchain_bridge_status_tx_hash_get(
        self, token: str, tx_hash: str, *, request_options: RequestOptionsOrDict | None = None
    ) -> ApiResult[Any, XchainBridgeStatusCheckoutTokenXchainBridgeStatusTxHashGetErrorBody]:
        """Poll Allbridge for cross-chain transfer completion + advance the bridge-attempt lifecycle.

        Reads ``tx_hash`` as the SOURCE-chain tx (the one MetaMask returned). Looks up the persisted attempt by
        source_tx_hash, polls Allbridge, and on completion records the destination tx hash on the attempt row so the
        verifier can run against the SPECIFIC dest tx (not "any matching tx in window").

        Idempotent — repeated polls only update DB state on transitions.

        Args:
            token: Value sent with the request.
            tx_hash: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="GET",
            url_template=self._server.default("/checkout/{token}/xchain/bridge-status/{tx_hash}"),
            path_params=[param[str]("token", token), param[str]("tx_hash", tx_hash)],
            decoder=json_decoder[Any],
            error_mapper=xchain_bridge_status_checkout_token_xchain_bridge_status_tx_hash_get_error_mapper,
            request_options=request_options,
        )

    def xchain_optin_submit_checkout_token_xchain_optin_submit_post(
        self, token: str, *, request_options: RequestOptionsOrDict | None = None
    ) -> ApiResult[Any, XchainOptinSubmitCheckoutTokenXchainOptinSubmitPostErrorBody]:
        """Sign and submit the pending USDCa opt-in transaction. Body: { "evm_address": "0x...", "signature": "0x..." }
        Returns: { "optin_tx_id": "..." }

        Args:
            token: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/checkout/{token}/xchain/optin-submit"),
            path_params=[param[str]("token", token)],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            decoder=json_decoder[Any],
            error_mapper=xchain_optin_submit_checkout_token_xchain_optin_submit_post_error_mapper,
            request_options=request_options,
        )

    def xchain_prepare_checkout_token_xchain_prepare_post(
        self, token: str, *, request_options: RequestOptionsOrDict | None = None
    ) -> ApiResult[Any, XchainPrepareCheckoutTokenXchainPreparePostErrorBody]:
        """Derive the Algorand LogicSig address for an EVM wallet and check funding. If sufficiently funded, builds the
        unsigned payment tx ready for EIP-712 signing. Body: { "evm_address": "0x..." }

        Args:
            token: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/checkout/{token}/xchain/prepare"),
            path_params=[param[str]("token", token)],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            decoder=json_decoder[Any],
            error_mapper=xchain_prepare_checkout_token_xchain_prepare_post_error_mapper,
            request_options=request_options,
        )

    def xchain_prepare_optin_checkout_token_xchain_prepare_optin_post(
        self, token: str, *, request_options: RequestOptionsOrDict | None = None
    ) -> ApiResult[Any, XchainPrepareOptinCheckoutTokenXchainPrepareOptinPostErrorBody]:
        """Fund the LogicSig address from the platform sponsor wallet and build an unsigned USDCa opt-in transaction for
        EIP-712 signing. Body: { "evm_address": "0x..." } Returns: { "eip712_message": {...} }

        Args:
            token: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/checkout/{token}/xchain/prepare-optin"),
            path_params=[param[str]("token", token)],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            decoder=json_decoder[Any],
            error_mapper=xchain_prepare_optin_checkout_token_xchain_prepare_optin_post_error_mapper,
            request_options=request_options,
        )

    def xchain_source_tx_recorded_checkout_token_xchain_source_tx_recorded_post(
        self, token: str, *, request_options: RequestOptionsOrDict | None = None
    ) -> ApiResult[Any, XchainSourceTxRecordedCheckoutTokenXchainSourceTxRecordedPostErrorBody]:
        """Called by the frontend immediately after MetaMask returns a tx hash for the swapAndBridge call. Records the
        source_tx_hash on the bridge-attempt row, advancing its state from ``pending_signature`` to ``pending_bridge``.

        Body: { attempt_id: int, source_tx_hash: str }

        Idempotent: re-POSTing with the same source_tx_hash for the same attempt is a no-op. Mismatched source_tx_hash
        on a row that already has one is rejected with 400 — exactly one source tx per attempt.

        Per Comet review 2026-05-04 — without this, AlgoVoi can't reconcile Allbridge's destination tx back to the
        shopper's checkout.

        Args:
            token: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/checkout/{token}/xchain/source-tx-recorded"),
            path_params=[param[str]("token", token)],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            decoder=json_decoder[Any],
            error_mapper=xchain_source_tx_recorded_checkout_token_xchain_source_tx_recorded_post_error_mapper,
            request_options=request_options,
        )

    def xchain_submit_checkout_token_xchain_submit_post(
        self, token: str, *, request_options: RequestOptionsOrDict | None = None
    ) -> ApiResult[Any, XchainSubmitCheckoutTokenXchainSubmitPostErrorBody]:
        """Sign and submit the pending xChain transaction using the EVM wallet's EIP-712 signature. Body: {
        "evm_address": "0x...", "signature": "0x..." } Returns { "tx_id": "..." }

        Args:
            token: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/checkout/{token}/xchain/submit"),
            path_params=[param[str]("token", token)],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            decoder=json_decoder[Any],
            error_mapper=xchain_submit_checkout_token_xchain_submit_post_error_mapper,
            request_options=request_options,
        )


class AsyncCheckoutWithRawResponse(BaseRawResponse[AsyncRawClient, Server]):
    async def abandon_checkout_checkout_token_abandon_post(
        self, token: str, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> ApiResult[Any, AbandonCheckoutCheckoutTokenAbandonPostErrorBody]:
        """Customer-initiated checkout abandonment.

        No ``cancel_secret`` required: anyone who has the checkout URL can already walk away from their own checkout.
        This endpoint just makes the abandonment EXPLICIT to the platform — without it, the merchant order stays in
        ``Pending`` indefinitely, and OpenCart's ``algovoi.callback`` polling our ``/status`` would still see
        ``active``, leading to confusing UX where a cancelled checkout returns to the merchant's checkout page instead
        of the merchant's "order cancelled" page.

        Only ``active`` links can be abandoned:
        * ``paid`` → 409 Conflict (let the JS show "Payment confirmed" instead)
        * ``cancelled``→ 200 (idempotent — already cancelled)
        * ``expired`` → 410 Gone

        On success: marks ``link.status = 'cancelled'`` AND notifies the merchant platform (OpenCart etc.) to mark the
        order as Cancelled on their side. Always returns the redirect_url so the JS can wire the "Return to store" link
        target.

        Args:
            token: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/checkout/{token}/abandon"),
            path_params=[param[str]("token", token)],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            decoder=async_json_decoder[Any],
            error_mapper=abandon_checkout_checkout_token_abandon_post_error_mapper,
            request_options=request_options,
        )

    async def cancel_checkout_checkout_token_cancel_post(
        self,
        token: str,
        body: CancelCheckoutRequest | CancelCheckoutRequestDict,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[Any, CancelCheckoutCheckoutTokenCancelPostErrorBody]:
        """Cancel an active checkout link. Sets status to 'cancelled'.

        F5 security fix: requires cancel_secret in the request body. The secret is generated at link-creation time and
        returned to the merchant only — it is never embedded in the public checkout page. This prevents an attacker who
        merely knows the checkout URL from cancelling the link.

        Only active links can be cancelled. Paid/expired/already-cancelled links return 409/410. Returns redirect_url so
        callers can redirect customers.

        Args:
            token: Value sent with the request.
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/checkout/{token}/cancel"),
            path_params=[param[str]("token", token)],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[CancelCheckoutRequest | CancelCheckoutRequestDict](body),
            decoder=async_json_decoder[Any],
            error_mapper=cancel_checkout_checkout_token_cancel_post_error_mapper,
            request_options=request_options,
        )

    async def checkout_build_txn_checkout_token_build_txn_get(
        self, token: str, sender: str, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> ApiResult[Any, CheckoutBuildTxnCheckoutTokenBuildTxnGetErrorBody]:
        """Build an unsigned Algorand/VOI transaction for WalletConnect signing. Caller supplies ?sender=. Returns
        {unsigned_txn: } ready to pass straight to algo_signTxn — no algosdk needed in the browser.

        Args:
            token: Value sent with the request.
            sender: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="GET",
            url_template=self._server.default("/checkout/{token}/build-txn"),
            path_params=[param[str]("token", token)],
            query_params=[param[str]("sender", sender)],
            decoder=async_json_decoder[Any],
            error_mapper=checkout_build_txn_checkout_token_build_txn_get_error_mapper,
            request_options=request_options,
        )

    async def checkout_qr_checkout_token_qr_get(
        self, token: str, data: str, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> ApiResult[Any, CheckoutQrCheckoutTokenQrGetErrorBody]:
        """Generate a QR code PNG for any short string (used for WalletConnect pairing URIs). Returns image/png so the
        browser can use it as without any JS QR library.

        Args:
            token: Value sent with the request.
            data: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="GET",
            url_template=self._server.default("/checkout/{token}/qr"),
            path_params=[param[str]("token", token)],
            query_params=[param[str]("data", data)],
            decoder=async_json_decoder[Any],
            error_mapper=checkout_qr_checkout_token_qr_get_error_mapper,
            request_options=request_options,
        )

    async def checkout_status_checkout_token_status_get(
        self, token: str, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> ApiResult[Any, CheckoutStatusCheckoutTokenStatusGetErrorBody]:
        """Polling endpoint — returns whether the link has been paid.

        Safe to call repeatedly; does not mutate state. Returns { "status": "active"|"paid"|"expired"|"cancelled",
        "redirect_url": str|null }

        Args:
            token: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="GET",
            url_template=self._server.default("/checkout/{token}/status"),
            path_params=[param[str]("token", token)],
            decoder=async_json_decoder[Any],
            error_mapper=checkout_status_checkout_token_status_get_error_mapper,
            request_options=request_options,
        )

    async def checkout_submit_txn_checkout_token_submit_txn_post(
        self, token: str, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> ApiResult[Any, CheckoutSubmitTxnCheckoutTokenSubmitTxnPostErrorBody]:
        """Accept a base64-encoded signed Algorand/VOI transaction, submit it to algod, and return the tx_id for
        verification via the existing /verify endpoint.

        Args:
            token: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/checkout/{token}/submit-txn"),
            path_params=[param[str]("token", token)],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            decoder=async_json_decoder[Any],
            error_mapper=checkout_submit_txn_checkout_token_submit_txn_post_error_mapper,
            request_options=request_options,
        )

    async def detect_payment_checkout_token_detect_get(
        self, token: str, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> ApiResult[Any, DetectPaymentCheckoutTokenDetectGetErrorBody]:
        """Auto-detect inbound payment by polling the chain's indexer/mirror node.

        Supports all chains:
        - Algorand/VOI: queries indexer /v2/transactions?address=...¬e-prefix=...
        - Hedera: queries Mirror Node /api/v1/transactions?account.id=...

        Returns {"found": true, "tx_id": "..."} when detected, or {"found": false}.

        Args:
            token: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="GET",
            url_template=self._server.default("/checkout/{token}/detect"),
            path_params=[param[str]("token", token)],
            decoder=async_json_decoder[Any],
            error_mapper=detect_payment_checkout_token_detect_get_error_mapper,
            request_options=request_options,
        )

    async def submit_sponsored_checkout_token_submit_sponsored_post(
        self, token: str, body: dict[str, Any], *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> ApiResult[Any, SubmitSponsoredCheckoutTokenSubmitSponsoredPostErrorBody]:
        """Accept a customer's signed 0-fee transaction and submit it via the tenant's sponsor wallet (atomic group fee
        pooling).

        Body: { "signed_tx": base64, "chain": "algorand-mainnet" | "voi-mainnet" }

        If the tenant has no sponsor wallet configured, returns {"error": "not_sponsored", "fallback": true} so the
        client can fall back to normal payment flow.

        Args:
            token: Value sent with the request.
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/checkout/{token}/submit-sponsored"),
            path_params=[param[str]("token", token)],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[dict[str, Any]](body),
            decoder=async_json_decoder[Any],
            error_mapper=submit_sponsored_checkout_token_submit_sponsored_post_error_mapper,
            request_options=request_options,
        )

    async def verify_checkout_checkout_token_verify_post(
        self,
        token: str,
        body: CheckoutVerifyRequest | CheckoutVerifyRequestDict,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[CheckoutVerifyResponse, VerifyCheckoutCheckoutTokenVerifyPostErrorBody]:
        """Verify the payer's on-chain transaction and mark the payment link paid.

        The payer must have sent exactly the required amount to the receiver address on the correct chain. The
        facilitator performs the on-chain verification.

        Returns the redirect_url on success so the browser JS can redirect. Returns 422 if the transaction is invalid or
        cannot be verified. Returns 409 if the link is already paid. Returns 410 if the link is expired or cancelled.

        Args:
            token: Value sent with the request.
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/checkout/{token}/verify"),
            path_params=[param[str]("token", token)],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[CheckoutVerifyRequest | CheckoutVerifyRequestDict](body),
            decoder=async_json_decoder[CheckoutVerifyResponse],
            error_mapper=verify_checkout_checkout_token_verify_post_error_mapper,
            request_options=request_options,
        )

    async def xchain_bridge_info_checkout_token_xchain_bridge_info_get(
        self, token: str, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> ApiResult[Any, XchainBridgeInfoCheckoutTokenXchainBridgeInfoGetErrorBody]:
        """Return all EVM chains Allbridge supports as bridge SOURCES for the tenant's configured destination chain
        (Algorand USDCa or Solana USDC), pre-computed with the exact send amount (checkout amount + bridge fee).

        Also returns the destination metadata so the frontend can render the right "USDC on " label without a second
        round-trip.

        Args:
            token: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="GET",
            url_template=self._server.default("/checkout/{token}/xchain/bridge-info"),
            path_params=[param[str]("token", token)],
            decoder=async_json_decoder[Any],
            error_mapper=xchain_bridge_info_checkout_token_xchain_bridge_info_get_error_mapper,
            request_options=request_options,
        )

    async def xchain_bridge_send_checkout_token_xchain_bridge_send_post(
        self, token: str, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> ApiResult[Any, XchainBridgeSendCheckoutTokenXchainBridgeSendPostErrorBody]:
        """Build the swapAndBridge calldata server-side and return it for MetaMask to sign.

        Body schema: Required: evm_address, chain_id, usdc_address, bridge_amount One of: algo_address (legacy field
        name, used for Algorand destination) recipient_address (preferred — works for any destination)

        Returns: { to, data, value } — pass directly to eth_sendTransaction.

        The destination chain is taken from the tenant's xchain_destination_chain setting; the frontend doesn't pass it
        (and shouldn't be allowed to, because that would let a hostile shopper redirect bridge inflow to a different
        chain).

        Args:
            token: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/checkout/{token}/xchain/bridge-send"),
            path_params=[param[str]("token", token)],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            decoder=async_json_decoder[Any],
            error_mapper=xchain_bridge_send_checkout_token_xchain_bridge_send_post_error_mapper,
            request_options=request_options,
        )

    async def xchain_bridge_status_checkout_token_xchain_bridge_status_tx_hash_get(
        self, token: str, tx_hash: str, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> ApiResult[Any, XchainBridgeStatusCheckoutTokenXchainBridgeStatusTxHashGetErrorBody]:
        """Poll Allbridge for cross-chain transfer completion + advance the bridge-attempt lifecycle.

        Reads ``tx_hash`` as the SOURCE-chain tx (the one MetaMask returned). Looks up the persisted attempt by
        source_tx_hash, polls Allbridge, and on completion records the destination tx hash on the attempt row so the
        verifier can run against the SPECIFIC dest tx (not "any matching tx in window").

        Idempotent — repeated polls only update DB state on transitions.

        Args:
            token: Value sent with the request.
            tx_hash: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="GET",
            url_template=self._server.default("/checkout/{token}/xchain/bridge-status/{tx_hash}"),
            path_params=[param[str]("token", token), param[str]("tx_hash", tx_hash)],
            decoder=async_json_decoder[Any],
            error_mapper=xchain_bridge_status_checkout_token_xchain_bridge_status_tx_hash_get_error_mapper,
            request_options=request_options,
        )

    async def xchain_optin_submit_checkout_token_xchain_optin_submit_post(
        self, token: str, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> ApiResult[Any, XchainOptinSubmitCheckoutTokenXchainOptinSubmitPostErrorBody]:
        """Sign and submit the pending USDCa opt-in transaction. Body: { "evm_address": "0x...", "signature": "0x..." }
        Returns: { "optin_tx_id": "..." }

        Args:
            token: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/checkout/{token}/xchain/optin-submit"),
            path_params=[param[str]("token", token)],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            decoder=async_json_decoder[Any],
            error_mapper=xchain_optin_submit_checkout_token_xchain_optin_submit_post_error_mapper,
            request_options=request_options,
        )

    async def xchain_prepare_checkout_token_xchain_prepare_post(
        self, token: str, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> ApiResult[Any, XchainPrepareCheckoutTokenXchainPreparePostErrorBody]:
        """Derive the Algorand LogicSig address for an EVM wallet and check funding. If sufficiently funded, builds the
        unsigned payment tx ready for EIP-712 signing. Body: { "evm_address": "0x..." }

        Args:
            token: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/checkout/{token}/xchain/prepare"),
            path_params=[param[str]("token", token)],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            decoder=async_json_decoder[Any],
            error_mapper=xchain_prepare_checkout_token_xchain_prepare_post_error_mapper,
            request_options=request_options,
        )

    async def xchain_prepare_optin_checkout_token_xchain_prepare_optin_post(
        self, token: str, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> ApiResult[Any, XchainPrepareOptinCheckoutTokenXchainPrepareOptinPostErrorBody]:
        """Fund the LogicSig address from the platform sponsor wallet and build an unsigned USDCa opt-in transaction for
        EIP-712 signing. Body: { "evm_address": "0x..." } Returns: { "eip712_message": {...} }

        Args:
            token: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/checkout/{token}/xchain/prepare-optin"),
            path_params=[param[str]("token", token)],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            decoder=async_json_decoder[Any],
            error_mapper=xchain_prepare_optin_checkout_token_xchain_prepare_optin_post_error_mapper,
            request_options=request_options,
        )

    async def xchain_source_tx_recorded_checkout_token_xchain_source_tx_recorded_post(
        self, token: str, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> ApiResult[Any, XchainSourceTxRecordedCheckoutTokenXchainSourceTxRecordedPostErrorBody]:
        """Called by the frontend immediately after MetaMask returns a tx hash for the swapAndBridge call. Records the
        source_tx_hash on the bridge-attempt row, advancing its state from ``pending_signature`` to ``pending_bridge``.

        Body: { attempt_id: int, source_tx_hash: str }

        Idempotent: re-POSTing with the same source_tx_hash for the same attempt is a no-op. Mismatched source_tx_hash
        on a row that already has one is rejected with 400 — exactly one source tx per attempt.

        Per Comet review 2026-05-04 — without this, AlgoVoi can't reconcile Allbridge's destination tx back to the
        shopper's checkout.

        Args:
            token: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/checkout/{token}/xchain/source-tx-recorded"),
            path_params=[param[str]("token", token)],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            decoder=async_json_decoder[Any],
            error_mapper=xchain_source_tx_recorded_checkout_token_xchain_source_tx_recorded_post_error_mapper,
            request_options=request_options,
        )

    async def xchain_submit_checkout_token_xchain_submit_post(
        self, token: str, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> ApiResult[Any, XchainSubmitCheckoutTokenXchainSubmitPostErrorBody]:
        """Sign and submit the pending xChain transaction using the EVM wallet's EIP-712 signature. Body: {
        "evm_address": "0x...", "signature": "0x..." } Returns { "tx_id": "..." }

        Args:
            token: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/checkout/{token}/xchain/submit"),
            path_params=[param[str]("token", token)],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            decoder=async_json_decoder[Any],
            error_mapper=xchain_submit_checkout_token_xchain_submit_post_error_mapper,
            request_options=request_options,
        )
